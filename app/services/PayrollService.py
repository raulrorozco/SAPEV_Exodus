class PayrollService():

    @classmethod
    def getActivity(self, db):
        try:
            cursor = db.connection.cursor()
            cursor.callproc('spGetActivity')
            row = cursor.fetchall()
            cursor.close()
            if row:
                return row
            else:
                return None
        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def getPayrollByEvent(self, db,eventid):
        try:
            cursor = db.connection.cursor()
            cursor.callproc('spGetPayrollByEvent',(eventid,))
            rows = cursor.fetchall()
            cursor.close()
            if rows:
                lstPayroll = []
                for row in rows:
                    employee = (row[0],row[1],row[2],row[3],row[4],row[5],row[6],row[7],row[8])
                    lstPayroll.append(employee)
                return lstPayroll
            else:
                return None
        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def NewPayroll(self, db,eventid,employeeid,activityid,comments,pay,anticipo):
        try:
            cursor = db.connection.cursor()
            cursor.callproc('spNewPayroll', (eventid,employeeid,activityid,comments,pay,anticipo))
            row = cursor.fetchall()
            cursor.close()
            if row:
                return row
            else:
                return None
        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def getPayrollByDate(self, db,start,end):
        try:
            cursor = db.connection.cursor()
            cursor.callproc('spGetPayrollByDate',(start,end,))
            rows = cursor.fetchall()
            cursor.close()
            if rows:
                employee= None
                dictEmployeeEvents = {}
                lstEvents=[]
                for row in rows:
                    if row[1] != employee:
                        employee=row[1]
                        event={
                            'id':row[0],
                            'lastname':row[2],
                            'evento':row[3],
                            'actividad':row[4],
                            'comentarios':row[5],
                            'pago':row[6],
                            'fecha':row[7],
                            'anticipo':row[8]
                        }
                        lstEvents.append(event)
                        dictEmployeeEvents.update({employee:lstEvents})
                    else:
                        event={
                            'id':row[0],
                            'lastname':row[2],
                            'evento':row[3],
                            'actividad':row[4],
                            'comentarios':row[5],
                            'pago':row[6],
                            'fecha':row[7],
                            'anticipo':row[8]
                        }
                        dictEmployeeEvents[employee].append(event)
                    lstEvents=[]
                return dictEmployeeEvents
            else:
                return None
        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def getPayrollByID(self, db,payrollid):
        try:
            cursor = db.connection.cursor()
            cursor.callproc('spGetPayrollByID',(payrollid,))
            rows = cursor.fetchall()
            cursor.close()
            if rows:
                return rows[0]
            else:
                return None
        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def EditPayroll(self, db,payrollid,eventid,employeeid,activityid,comments,pay,anticipo):
        try:
            cursor = db.connection.cursor()
            cursor.callproc('spEditPayroll', (payrollid,eventid,employeeid,activityid,comments,pay,anticipo))
            row = cursor.fetchall()
            cursor.close()
            if row:
                return row
            else:
                return None
        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def deletePayroll(self, db,payrollid):
        try:
            cursor = db.connection.cursor()
            cursor.callproc('spDeletePayroll', (payrollid,))
            row = cursor.fetchall()
            cursor.close()
            if row:
                return row
            else:
                return None
        except Exception as ex:
            raise Exception(ex)

    