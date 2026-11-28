from app.models.Employee import Employee

class EmployeeService():

    @classmethod
    def getEmployees(self, db):
        try:
            cursor = db.connection.cursor()
            cursor.callproc('spGetEmployees')
            rows = cursor.fetchall()
            cursor.close()
            if rows:
                lstEmployees = []
                for row in rows:
                    employee = (row[0],row[1],row[2],row[3],row[4])
                    lstEmployees.append(employee)
                return lstEmployees
            else:
                return None
        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def NewEmployee(self, db,employee):
        try:
            cursor = db.connection.cursor()
            cursor.callproc('spNewEmployee', (employee.firstname,employee.lastname,employee.cellphone,))
            row = cursor.fetchall()
            cursor.close()
            if row:
                return row
            else:
                return None
        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def getEmployee(self, db, id):
        try:
            cursor = db.connection.cursor()
            cursor.callproc('spGetEmployeeByID', (id,))
            row = cursor.fetchall()
            cursor.close()
            if row:
                return row[0]   
            else:
                return None
        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def EditEmployee(self, db,employee):
        try:
            cursor = db.connection.cursor()
            cursor.callproc('spEditEmployee', (employee.id,employee.firstname,employee.lastname,employee.cellphone,))
            row = cursor.fetchall()
            cursor.close()
            if row:
                return row
            else:
                return None
        except Exception as ex:
            raise Exception(ex)