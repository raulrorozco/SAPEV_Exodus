from app.models.User import User

class UserService():

    @classmethod
    def login(self, db, user):
        try:
            cursor = db.connection.cursor()
            cursor.callproc('spGetUser', (user.username,))
            row = cursor.fetchall()
            cursor.close()
            if row:
                user = User(row[0][0], row[0][1],User.check_password(row[0][2], user.password), row[0][3])
                return user
            else:
                return None
        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def getUser(self, db, id):
        try:
            cursor = db.connection.cursor()
            cursor.callproc('spGetUserByID', (id,))
            row = cursor.fetchall()
            cursor.close()
            if row:
                return row[0]   
            else:
                return None
        except Exception as ex:
            raise Exception(ex)


    @classmethod
    def getUsers(self, db):
        try:
            cursor = db.connection.cursor()
            cursor.callproc('spGetUsers', (0,))
            rows = cursor.fetchall()
            if rows:
                lstUsers = []
                for row in rows:
                    user = (row[0],row[1],row[2],row[3])
                    lstUsers.append(user)
                users = lstUsers
                return users
            else:
                return None
        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def NewUser(self, db,username,password,fullname):
        try:
            cursor = db.connection.cursor()
            cursor.callproc('spNewUser', (username,password,fullname,))
            row = cursor.fetchall()
            cursor.close()
            if row:
                return row
            else:
                return None
        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def EditUser(self, db,id,user,fullname):
        try:
            cursor = db.connection.cursor()
            cursor.callproc('spEditUser', (id,user,fullname,))
            row = cursor.fetchall()
            cursor.close()
            if row:
                return row
            else:
                return None
        except Exception as ex:
            raise Exception(ex)

    @classmethod
    def EditPassword(self, db, id, password):
        try:
            cursor = db.connection.cursor()
            cursor.callproc('spEditPassword', (id,password,))
            row = cursor.fetchall()
            cursor.close()
            if row:
                return row
            else:
                return None
        except Exception as ex:
            raise Exception(ex)

    
    