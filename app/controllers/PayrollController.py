from flask import Blueprint,render_template,request,flash,redirect,url_for,make_response
from app.extensions import db
from app.services.PayrollService import PayrollService
from app.services.EventService import EventService
from app.services.EmployeeService import EmployeeService
from config import config
import pdfkit 

Payroll = Blueprint('Payroll', __name__)

@Payroll.route('/',methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        start= request.form['txtStart']
        end = request.form['txtEnd']
        payroll = PayrollService.getPayrollByDate(db,start,end)
        events = EventService.getEventByDate(db, start,end)
        employees = EmployeeService.getEmployees(db)
        activities = PayrollService.getActivity(db)  
        return render_template('modules/payroll/payroll.html',payroll=payroll,start=start,end=end,events=events,employees=employees,activities=activities)
    else:
        return render_template('modules/payroll/payroll.html')

@Payroll.route('/addEmployeeEvent', methods=['GET','POST'])
def addEmployeeEvent():
    if request.method == 'POST':
        start= request.form['txtStart']
        end = request.form['txtEnd']
        addedEmployeeEvent = PayrollService.NewPayroll(db, request.form['slcEventid'], request.form['slcEmployeeid'], request.form['slcActivityid'], request.form['txtComments'], request.form['txtPay'], request.form['txtAnticipo'])
        if addedEmployeeEvent:
            flash('No fue posible agregar el empleado al evento','alert-danger')
        else:
            flash('Empleado agregado correctamente','alert-success')
        payroll = PayrollService.getPayrollByDate(db,start,end)
        events = EventService.getEventByDate(db, start,end)
        employees = EmployeeService.getEmployees(db)
        activities = PayrollService.getActivity(db) 
        return render_template('modules/payroll/payroll.html',payroll=payroll,start=start,end=end,events=events,employees=employees,activities=activities)
    else:
        return render_template('modules/payroll/payroll.html')

@Payroll.route('/editPayroll/<int:payrollid>/<string:start>/<string:end>',methods=['GET','POST'])
def editPayroll(payrollid, start, end):
    if request.method == 'POST':
        payrollid = request.form['payrollid']
        eventid = request.form['eventid']
        addedEmployeeEvent = PayrollService.EditPayroll(db, payrollid,eventid, request.form['slcEmployeeid'], request.form['slcActivityid'],request.form['txtComents'], request.form['txtPay'], request.form['txtAnticipo'])
        if addedEmployeeEvent:
            flash('No fue posible actualizar','alert-danger')
        else:
            flash('Actualizado correctamente','alert-success')
        payroll = PayrollService.getPayrollByDate(db,start,end)
        events = EventService.getEventByDate(db, start,end)
        employees = EmployeeService.getEmployees(db)
        activities = PayrollService.getActivity(db) 
        return render_template('modules/payroll/payroll.html',payroll=payroll,start=start,end=end,events=events,employees=employees,activities=activities)
    else:
        payroll= PayrollService.getPayrollByID(db,payrollid)
        employees = EmployeeService.getEmployees(db)
        activities = PayrollService.getActivity(db)
        return render_template('modules/payroll/editpayroll.html',payroll=payroll,employees=employees,activities=activities,start=start,end=end)

@Payroll.route('/pdfPayroll',methods=['GET'])
def pdfPayroll():
    start= request.args['start']
    end = request.args['end']
    payroll = PayrollService.getPayrollByDate(db,start,end)
    rendered = render_template('modules/payroll/pdfPayroll.html',payroll=payroll,start=start,end=end)
    configuration = pdfkit.configuration(wkhtmltopdf=config['development'].WKHTMLTOPDF_PATH)
    pdf = pdfkit.from_string(rendered,False,configuration=configuration)

    response=make_response(pdf)
    response.headers['Content-Type'] = 'application/pdf'
    response.headers['Content-Disposition'] = 'atachment;filename=Nomina'+start+'_'+end+'.pdf'

    return response

@Payroll.route('/deletePayroll/<int:id>/<string:start>/<string:end>',methods=['GET'])
def deletePayroll(id, start, end):
    deletedPayroll = PayrollService.deletePayroll(db,id)
    if deletedPayroll:
        flash('No fue posible eliminar','alert-info')
    else:
        flash('Registro eliminado','alert-danger')
    payroll = PayrollService.getPayrollByDate(db,start,end)
    events = EventService.getEventByDate(db, start,end)
    employees = EmployeeService.getEmployees(db)
    activities = PayrollService.getActivity(db) 
    return render_template('modules/payroll/payroll.html',payroll=payroll,start=start,end=end,events=events,employees=employees,activities=activities)

