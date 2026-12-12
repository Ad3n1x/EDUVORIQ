from database import connect
from modules.permission import Permission


class Teacher:
    def __init__(self, session):
        self.conn = connect()
        self.mycursor = self.conn.cursor(dictionary=True)
        self.school_id = session["school"]["school_id"]
        self.permission = Permission(session)

    def viewTeachers(self):
        if not self.permission.hasPermission("staff.view"):
            return {"status": False, "message": "You do not have permission to view teachers"}
        self.mycursor.execute("SELECT * FROM staff WHERE school_id = %s AND (designation LIKE %s OR department LIKE %s) ORDER BY last_name", (self.school_id, "%teacher%", "%academic%"))
        return {"status": True, "message": "Teacher records loaded", "data": self.mycursor.fetchall()}

    def assignTeacherToSubject(self, class_id, subject_id, staff_id):
        try:
            if not self.permission.hasPermission("classes.manage"):
                return {"status": False, "message": "You do not have permission to assign teachers to class subjects"}

            query = "SELECT * FROM staff WHERE school_id = %s AND staff_id = %s"
            self.mycursor.execute(query, (self.school_id, staff_id))
            staff = self.mycursor.fetchone()
            if staff is None:
                return {"status": False, "message": "Staff member not found in this school"}

            query = "INSERT INTO class_subjects (school_id, class_id, subject_id, teacher_staff_id) VALUES (%s, %s, %s, %s) ON DUPLICATE KEY UPDATE teacher_staff_id = VALUES(teacher_staff_id)"
            self.mycursor.execute(query, (self.school_id, class_id, subject_id, staff_id))
            return {"status": True, "message": "Teacher assigned successfully"}
        except Exception as error:
            return {"status": False, "message": str(error)}
