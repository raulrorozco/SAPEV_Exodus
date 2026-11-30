from app.models.Event import Event

class EventService():

    @classmethod
    def getEvents(self, db):
        try:
            cursor = db.connection.cursor()
            cursor.callproc('spGetEvents')
            rows = cursor.fetchall()
            cursor.close()
            if rows:
                lstEvents = []
                for row in rows:
                    event = (row[0],row[1],row[2],row[3],row[4],row[5],row[6])
                    lstEvents.append(event)
                return lstEvents
            else:
                return None
        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def getEvent(self, db, id):
        try:
            cursor = db.connection.cursor()
            cursor.callproc('spGetEventByID', (id,))
            row = cursor.fetchall()
            cursor.close()
            if row :
                return row[0]
            else:
                return None
        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def getEventByDate(self, db, start,end):
        try:
            cursor = db.connection.cursor()
            cursor.callproc('spGetEventByDate', (start,end))
            rows = cursor.fetchall()
            cursor.close()
            if rows :
                return rows
            else:
                return None
        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def NewEvent(self, db,event):
        try:
            cursor = db.connection.cursor()
            cursor.callproc('spNewEvent', (event.event,event.start,event.end,event.ubication,event.description,event.clientid,))
            row = cursor.fetchall()
            cursor.close()
            if row:
                return row
            else:
                return None
        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def EditEvent(self, db,event):
        try:
            cursor = db.connection.cursor()
            cursor.callproc('spEditEvent', (event.id,event.event,event.start,event.end,event.ubication,event.description,event.clientid,))
            row = cursor.fetchall()
            cursor.close()
            if row:
                return row
            else:
                return None
        except Exception as ex:
            raise Exception(ex)