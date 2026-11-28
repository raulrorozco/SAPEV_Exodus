from flask_mysqldb import MySQL
from flask_wtf.csrf import CSRFProtect

db=MySQL()
csrf = CSRFProtect()
