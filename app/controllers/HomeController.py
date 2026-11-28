from flask import Blueprint, render_template
from app.controllers.LoginController import login_required

Home = Blueprint('Home', __name__)

@Home.route('/')
@login_required
def index():
        return render_template('modules/home.html')