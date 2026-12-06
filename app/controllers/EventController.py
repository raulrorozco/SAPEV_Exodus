from flask import Blueprint,render_template,request,flash,redirect,url_for
from app.extensions import db
from app.models.Event import Event
from app.services.ClientService import ClientService
from app.services.EmployeeService import EmployeeService
from app.services.EventService import EventService
from app.services.PayrollService import PayrollService

Events = Blueprint('Events', __name__)

@Events.route('/')
def index():
    rows = EventService.getEvents(db)
    lstEvents=[]
    for row in rows:
        start=row[2]
        end= row[3]
        event = {
                'id':row[0],
                'title':row[1],
                'start':start.strftime('%Y-%m-%d'),
                'end':end.strftime('%Y-%m-%d')
            }
        lstEvents.append(event)
    return render_template('modules/events/calendar.html',events=lstEvents)

@Events.route('/NewEvent', methods=['GET', 'POST'])
def NewEvent():
    if request.method == 'POST':
        event = Event(0,request.form['txtEvent'], request.form['txtStart'], request.form['txtEnd'],request.form['txtUbication'],request.form['txtDescription'],request.form['slcClientid'])
        addedEvent = EventService.NewEvent(db, event)
        if addedEvent:
            flash('No fue posible agregar el evento','alert-danger')
            return render_template('modules/events/calendar.html')
        else:
            flash('Evento agregado correctamente','alert-success')
            return redirect(url_for('Events.index'))
    else:
        clients = ClientService.getClients(db)
        return render_template('modules/events/newevent.html',clients=clients)

@Events.route('/EditEvent', methods=['GET', 'POST'])
def EditEvent():
    if request.method == 'POST':
        eventid = request.form['eventid']
        event = Event(eventid,request.form['txtEvent'], request.form['txtStart'], request.form['txtEnd'],request.form['txtUbication'],request.form['txtDescription'],request.form['slcClientid'])
        editedEvent = EventService.EditEvent(db, event)
        if editedEvent:
            flash('No fue posible actualizar el evento','alert-danger')
        else:
            flash('Evento actualizado correctamente','alert-success')
        event = EventService.getEvent(db, eventid)
        employees = EmployeeService.getEmployees(db)
        activities = PayrollService.getActivity(db)
        payroll = PayrollService.getPayrollByEvent(db,eventid)
        return render_template('modules/events/eventdetail.html',event=event,employees=employees,activities=activities,payroll=payroll)
    else:
        eventid = request.args['eventid']
        event = EventService.getEvent(db, eventid)
        clients = ClientService.getClients(db)
        return render_template('modules/events/editevent.html',clients=clients,event=event)

@Events.route('/EventDetail', methods=['GET', 'POST'])
def EventDetail():
    if request.method == 'POST':
        eventid = request.form['eventid']
        addedEmployeeEvent = PayrollService.NewPayroll(db, eventid, request.form['slcEmployeeid'], request.form['slcActivityid'],request.form['txtComents'], request.form['txtPay'], request.form['txtAnticipo'])
        if addedEmployeeEvent:
            flash('No fue posible agregar empleado','alert-danger')
        else:
            flash('Empleado agregado correctamente','alert-success')
        event = EventService.getEvent(db, eventid)
        employees = EmployeeService.getEmployees(db)
        activities = PayrollService.getActivity(db)
        payroll = PayrollService.getPayrollByEvent(db,eventid)
        return render_template('modules/events/eventdetail.html',event=event,employees=employees,activities=activities,payroll=payroll)
    else:
        eventid = request.args['eventid']
        event = EventService.getEvent(db, eventid)
        employees = EmployeeService.getEmployees(db)
        activities = PayrollService.getActivity(db)
        payroll = PayrollService.getPayrollByEvent(db,eventid)
        return render_template('modules/events/eventdetail.html',event=event,employees=employees,activities=activities,payroll=payroll)

@Events.route('/editEventPayroll/<int:payrollid>',methods=['GET','POST'])
def editEventPayroll(payrollid):
    if request.method == 'POST':
        eventid = request.form['eventid']
        addedEmployeeEvent = PayrollService.EditPayroll(db, payrollid,eventid, request.form['slcEmployeeid'], request.form['slcActivityid'],request.form['txtComents'], request.form['txtPay'], request.form['txtAnticipo'])
        if addedEmployeeEvent:
            flash('No fue posible actualizar','alert-danger')
        else:
            flash('Actualizado correctamente','alert-success')
        event = EventService.getEvent(db, eventid)
        employees = EmployeeService.getEmployees(db)
        activities = PayrollService.getActivity(db)
        payroll = PayrollService.getPayrollByEvent(db,eventid)
        return render_template('modules/events/eventdetail.html',event=event,employees=employees,activities=activities,payroll=payroll)
    else:
        payroll= PayrollService.getPayrollByID(db,payrollid)
        employees = EmployeeService.getEmployees(db)
        activities = PayrollService.getActivity(db)
        return render_template('modules/events/editeventpayroll.html',payroll=payroll,employees=employees,activities=activities)