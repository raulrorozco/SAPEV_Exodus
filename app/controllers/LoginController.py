from flask import Blueprint, render_template, request, redirect, url_for, flash,session
from functools import wraps
from app.extensions import db
#Models
from app.models.User import User
#Services
from app.services.UserService import UserService

Login = Blueprint('Login', __name__)

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not session.get('loggedin'):
            # Si entra directo, lo rebota a la página de bienvenida o login
            return redirect(url_for('Login.index'))
        return f(*args, **kwargs)
    return decorated_function

@Login.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        user = User(0, request.form['txtUser'], request.form['txtPassword'])
        loggedUser = UserService.login(db, user)
        if loggedUser:
            if loggedUser.password:
                session['loggedin'] = True
                session['id']= loggedUser.id
                session['username']= loggedUser.fullname
                return redirect(url_for('Home.index'))
            else:
                flash('Contraseña incorrecta')
                return render_template('modules/authentication/login.html')
        else:
            flash('Usuario no encontrado')
            return render_template('modules/authentication/login.html')
    else:
        return render_template('modules/authentication/login.html')

@Login.route('/logout')
def logout():
    session.pop('loggedin',None)
    session.pop('id',None)
    session.pop('username',None)
    return redirect(url_for('Login.index'))