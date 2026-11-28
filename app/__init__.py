from flask import Flask
from app.extensions import csrf, db
from app.controllers.HomeController import Home
from app.controllers.LoginController import Login
from app.controllers.UsersController import Users
from app.controllers.EmployeeController import Employees
from app.controllers.ClientController import Clients
from app.controllers.EventController import Events
from app.controllers.PayrollController import Payroll

def create_app():
    app = Flask(__name__)

    #Vincular extensiones con la aplicacion actual
    db.init_app(app)
    csrf.init_app(app)

    # Registrar rutas(Blueprints)
    app.register_blueprint(Login, url_prefix='/')
    app.register_blueprint(Home, url_prefix='/Home')
    app.register_blueprint(Users,url_prefix='/Users')
    app.register_blueprint(Employees,url_prefix='/Employees')
    app.register_blueprint(Clients,url_prefix='/Clients')
    app.register_blueprint(Events,url_prefix='/Events')
    app.register_blueprint(Payroll,url_prefix='/Payroll')

    return app