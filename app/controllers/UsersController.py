from flask import Blueprint,redirect,url_for, render_template,request,flash
from app.extensions import db
from app.models.User import User
from app.services.UserService import UserService

Users = Blueprint('Users', __name__)
@Users.route('/', methods=['GET', 'POST'])
def index():
    users = UserService.getUsers(db)
    return render_template('modules/users/users.html',users=users)

@Users.route('/NewUser', methods=['GET', 'POST'])
def NewUser():
    if request.method == 'POST':
        user = User(0, request.form['txtUser'], request.form['txtPassword'])
        loggedUser = UserService.login(db, user)
        if loggedUser:
            flash('El nombre de usuario ya existe','alert-danger')
            return render_template('modules/users/NewUser.html')
        else:
            UserService.NewUser(db,request.form['txtUser'],User.generate_password(request.form['txtPassword']),request.form['txtFullname'])
            flash('Usuario agregado correctamente','alert-success')
            return redirect(url_for('Users.index'))
    else:
        return render_template('modules/users/NewUser.html')

@Users.route('/EditUser', methods=['GET', 'POST'])
def EditUser():
    if request.method == 'POST':
        updatedUser = UserService.EditUser(db,request.form['txtUserid'],request.form['txtUser'],request.form['txtFullname'])
        if updatedUser:
            flash('No fue posible actualizar al usuario','alert-danger')
        else:
            flash('Usuario actualizado correctamente','alert-success') 
        return redirect(url_for('Users.index'))
    else:
        userid = request.args['userid']
        user = UserService.getUser(db,userid)
        return render_template('modules/users/edituser.html',user=user)

@Users.route('/EditPassword', methods=['GET', 'POST'])
def EditPassword():
    if request.method == 'POST':
        updatedUser = UserService.EditPassword(db,request.form['txtUserid'],User.generate_password(request.form['txtPassword']))
        if updatedUser:
            flash('No fue posible actualizar contraseña','alert-danger')
        else:
            flash('Contraseña actualizada correctamente','alert-success') 
        return redirect(url_for('Users.index'))
    else:
        userid = request.args['userid']
        user = UserService.getUser(db,userid)
        return render_template('modules/users/editpassword.html',user=user)
    