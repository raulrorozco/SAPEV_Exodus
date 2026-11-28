class ClientService():

    @classmethod
    def getClients(self, db):
        try:
            cursor = db.connection.cursor()
            cursor.callproc('spGetClients')
            rows = cursor.fetchall()
            if rows:
                lstClients = []
                for row in rows:
                    client = (row[0],row[1],row[2],row[3],row[4])
                    lstClients.append(client)
                return lstClients
            else:
                return None
        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def getClient(self, db, id):
        try:
            cursor = db.connection.cursor()
            cursor.callproc('spGetClientByID', (id,))
            row = cursor.fetchall()
            cursor.close()
            if row:
                return row[0]   
            else:
                return None
        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def NewClient(self, db,client):
        try:
            cursor = db.connection.cursor()
            cursor.callproc('spNewClient', (client.client,client.contactname,client.cellphone,client.rfc,))
            row = cursor.fetchall()
            cursor.close()
            if row:
                return row
            else:
                return None
        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def EditClient(self, db,id,client,contactname,cellphone,rfc):
        try:
            cursor = db.connection.cursor()
            cursor.callproc('spEditClient', (id,client,contactname,cellphone,rfc,))
            row = cursor.fetchall()
            cursor.close()
            if row:
                return row
            else:
                return None
        except Exception as ex:
            raise Exception(ex)