from flask import Blueprint,redirect,url_for, render_template,request,flash
from app.extensions import db
from app.models.Client import Client
from app.services.ClientService import ClientService

Clients = Blueprint('Clients', __name__)
@Clients.route('/', methods=['GET', 'POST'])
def index():
    client = ClientService.getClients(db)
    return render_template('modules/clients/clients.html',clients=client)

@Clients.route('/NewClient', methods=['GET', 'POST'])
def NewClient():
    if request.method == 'POST':
        client = Client(0,request.form['txtClient'], request.form['txtContactname'], request.form['txtCellphone'],request.form['txtRFC'])
        addedClient = ClientService.NewClient(db, client)
        if addedClient:
            flash('No fue posible agregar al cliente','alert-danger')
            return render_template('modules/clients/clients.html')
        else:
            flash('Cliente agregado correctamente','alert-success')
            return redirect(url_for('Clients.index'))
    else:
        return render_template('modules/clients/NewClient.html')

@Clients.route('/EditClient', methods=['GET', 'POST'])
def EditClient():
    if request.method == 'POST':
        print(request.form['txtClientid'])
        updatedClient = ClientService.EditClient(db,request.form['txtClientid'],request.form['txtClient'],request.form['txtContactname'],request.form['txtCellphone'],request.form['txtRFC'])
        if updatedClient:
            flash('No fue posible actualizar al cliente','alert-danger')
        else:
            flash('Cliente actualizado correctamente','alert-success') 
        return redirect(url_for('Clients.index'))
    else:
        clientid = request.args['clientid']
        client = ClientService.getClient(db,clientid)
        return render_template('modules/clients/editclient.html',client=client)