from flask import Blueprint,render_template,request,flash,redirect,url_for,make_response
from app.extensions import db
from app.services.PayrollService import PayrollService
from app.services.EventService import EventService
from app.services.EmployeeService import EmployeeService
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
        addedEmployeeEvent = PayrollService.NewPayroll(db, request.form['slcEventid'], request.form['slcEmployeeid'], request.form['slcActivityid'], request.form['txtComments'], request.form['txtPay'])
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

@Payroll.route('/editPayroll',methods=['GET','POST'])
def editPayroll():
    if request.method == 'POST':
        payrollid = request.form['payrollid']
        eventid = request.form['eventid']
        addedEmployeeEvent = PayrollService.EditPayroll(db, payrollid,eventid, request.form['slcEmployeeid'], request.form['slcActivityid'],request.form['txtComents'], request.form['txtPay'])
        if addedEmployeeEvent:
            flash('No fue posible actualizar','alert-danger')
        else:
            flash('Actualizado correctamente','alert-success')
        event = EventService.getEvent(db, eventid)
        employees = EmployeeService.getEmployees(db)
        activities = PayrollService.getActivity(db)
        payroll = PayrollService.getPayrollByEvent(db,eventid)
        return render_template('modules/events/eventdetail.html',event=event,employees=employees,activities=activities,payroll=payroll)
        # return render_template('modules/payroll/editpayroll.html')
    else:
        payrollid=request.args['payrollid']
        payroll= PayrollService.getPayrollByID(db,payrollid)
        employees = EmployeeService.getEmployees(db)
        activities = PayrollService.getActivity(db)
        return render_template('modules/payroll/editpayroll.html',payroll=payroll,employees=employees,activities=activities)

@Payroll.route('/pdfPayroll',methods=['GET'])
def pdfPayroll():
    start= request.args['start']
    end = request.args['end']
    payroll = PayrollService.getPayrollByDate(db,start,end)

    rendered = render_template('modules/payroll/pdfPayroll.html',payroll=payroll,start=start,end=end)
    css = ['app/static/css/pdfPayroll.css']
    config = pdfkit.configuration(wkhtmltopdf=r'C:\Program Files\wkhtmltopdf\bin\wkhtmltopdf.exe')
    pdf = pdfkit.from_string(rendered,False,configuration=config,css=css)

    response=make_response(pdf)
    response.headers['Content-Type'] = 'application/pdf'
    response.headers['Content-Disposition'] = 'atachment;filename=Nomina'+start+'_'+end+'.pdf'

    return response

