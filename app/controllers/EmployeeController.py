from flask import Blueprint,redirect,url_for, render_template,request,flash
from app.extensions import db
from app.models.Employee import Employee
from app.services.EmployeeService import EmployeeService
from app.services.UserService import UserService

Employees = Blueprint('Employees', __name__)

@Employees.route('/', methods=['GET', 'POST'])
def index():
    employee = EmployeeService.getEmployees(db)
    return render_template('modules/employees/employees.html',employees=employee)

@Employees.route('/NewEmployee', methods=['GET', 'POST'])
def NewEmployee():
    if request.method == 'POST':
        employee = Employee(0, request.form['txtFirstname'], request.form['txtLastname'],request.form['txtCellphone'])
        addedEmployee = EmployeeService.NewEmployee(db, employee)
        if addedEmployee:
            flash('No fue posible agregar al empleado','alert-danger')
            return render_template('modules/employees/employees.html')
        else:
            flash('Empleado agregado correctamente','alert-success')
            return redirect(url_for('Employees.index'))
    else: 
        usernames = UserService.getUsers(db)
        return render_template('modules/employees/NewEmployee.html',users=usernames)

@Employees.route('/EditEmployee', methods=['GET', 'POST'])
def EditEmployee():
    if request.method == 'POST':
        employee = Employee(request.form['txtEmployeeid'], request.form['txtFirstname'], request.form['txtLastname'],request.form['txtCellphone'])
        updatedEmployee = EmployeeService.EditEmployee(db,employee)
        if updatedEmployee:
            flash('No fue posible actualizar al empleado','alert-danger')
        else:
            flash('Empleado actualizado correctamente','alert-success') 
        return redirect(url_for('Employees.index'))
    else:
        employeeid = request.args['employeeid']
        employee = EmployeeService.getEmployee(db,employeeid)
        usernames = UserService.getUsers(db)
        return render_template('modules/employees/editemployee.html',employee=employee,users=usernames)