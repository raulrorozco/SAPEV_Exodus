from flask import Blueprint, render_template
from datetime import date, timedelta
from app.controllers.LoginController import login_required
from app.extensions import db
from app.services.EventService import EventService
from app.services.EmployeeService import EmployeeService

Home = Blueprint('Home', __name__)

@Home.route('/')
@login_required
def index():
        hoy = date.today()
        start = hoy - timedelta(days=hoy.weekday())
        end = start + timedelta(days=6)
        events = EventService.getEventByDate(db, start,end)
        employee = EmployeeService.getEmployees(db)
        return render_template('modules/home.html',employees=employee,events=events)