from database import connect
from modules.permission import Permission
import bcrypt
import re


class Staff:
    def __init__(self, session):
        self.conn = connect()
        self.mycursor = self.conn.cursor(dictionary=True)
        self.session = session
        self.school_id = session["school"]["school_id"]
        self.permission = Permission(session)

    def viewStaff(self):
        if not self.permission.hasPermission("staff.view"):
            return {"status": False, "message": "You do not have permission to view staff"}
        self.mycursor.execute("SELECT * FROM staff WHERE school_id = %s ORDER BY last_name, first_name", (self.school_id,))
        return {"status": True, "message": "Staff loaded", "data": self.mycursor.fetchall()}

    def viewStaffRoles(self):
        if not self.permission.isSchoolAdmin():
            return {"status": False, "message": "Only an Administrator or Principal can create staff accounts"}
        query = "SELECT * FROM roles WHERE role_code IN (%s, %s, %s, %s) ORDER BY role_name"
        self.mycursor.execute(query, ("teacher", "class_teacher", "accountant", "registrar"))
        return {"status": True, "message": "Staff roles loaded", "data": self.mycursor.fetchall()}

    def addStaff(self, staff_number, first_name, last_name, email=None, phone=None, department=None, designation=None):
        try:
            if not self.permission.hasPermission("staff.manage"):
                return {"status": False, "message": "You do not have permission to add staff"}

            query = "INSERT INTO staff (school_id, staff_number, first_name, last_name, email, phone, department, designation) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)"
            values = (self.school_id, staff_number, first_name, last_name, email, phone, department, designation)
            self.mycursor.execute(query, values)
            return {"status": True, "message": "Staff member added successfully"}
        except Exception as error:
            return {"status": False, "message": str(error)}

    def addStaffAccount(self, username, first_name, last_name, middle_name, email, phone, password, staff_number, department, designation, role_id):
        try:
            if not self.permission.isSchoolAdmin():
                return {"status": False, "message": "Only an Administrator or Principal can create staff accounts"}

            if not all([username, first_name, last_name, email, password, staff_number, role_id]):
                return {"status": False, "message": "Required staff account fields cannot be blank"}

            if not re.fullmatch(r"[\w.]+@[\w.]+\.[A-Za-z]{2,}", email):
                return {"status": False, "message": "Invalid email format"}

            if not re.match(r"(?=.*[A-Z])(?=.*[a-z])(?=.*[0-9])(?=.*[\W]).{8,}", password):
                return {"status": False, "message": "Password must contain uppercase, lowercase, number, symbol and at least 8 characters"}

            query = "SELECT * FROM roles WHERE role_id = %s"
            self.mycursor.execute(query, (role_id,))
            role = self.mycursor.fetchone()
            if role is None:
                return {"status": False, "message": "Selected role was not found"}

            if role["role_code"] not in ("teacher", "class_teacher", "accountant", "registrar"):
                return {"status": False, "message": "Choose a staff role. Administrator and Principal accounts cannot be created here"}

            query = "SELECT * FROM users WHERE username = %s OR email = %s"
            self.mycursor.execute(query, (username, email))
            existing_user = self.mycursor.fetchone()
            if existing_user:
                return {"status": False, "message": "Username or email already belongs to an account"}

            self.conn.start_transaction()

            password_hash = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt())
            query = """
                INSERT INTO users
                (username, email, password_hash, first_name, last_name, middle_name, phone, status)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """
            values = (username, email, password_hash, first_name, last_name, middle_name, phone, "active")
            self.mycursor.execute(query, values)
            user_id = self.mycursor.lastrowid

            query = "INSERT INTO school_users (school_id, user_id, status) VALUES (%s, %s, %s)"
            self.mycursor.execute(query, (self.school_id, user_id, "active"))
            school_user_id = self.mycursor.lastrowid

            query = """
                INSERT INTO staff
                (school_id, school_user_id, staff_number, first_name, last_name, middle_name, email, phone, department, designation)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """
            values = (
                self.school_id, school_user_id, staff_number, first_name,
                last_name, middle_name, email, phone, department, designation
            )
            self.mycursor.execute(query, values)

            query = """
                INSERT INTO user_roles
                (school_id, school_user_id, role_id, assigned_by_school_user_id)
                VALUES (%s, %s, %s, %s)
            """
            values = (
                self.school_id,
                school_user_id,
                role_id,
                self.session["school_users"]["school_user_id"]
            )
            self.mycursor.execute(query, values)

            self.conn.commit()
            return {"status": True, "message": f"{role['role_name']} account and staff record created successfully"}
        except Exception as error:
            self.conn.rollback()
            return {"status": False, "message": str(error)}
