from database import connect


class Attendance:
    def __init__(self, session):
        self.conn = connect()
        self.mycursor = self.conn.cursor(dictionary=True)
        self.school_id = session["school"]["school_id"]
        self.school_user_id = session["school_users"]["school_user_id"]

    def viewAttendance(self, attendance_date=None):
        query = "SELECT * FROM attendance WHERE school_id = %s"
        values = [self.school_id]
        if attendance_date:
            query += " AND attendance_date = %s"
            values.append(attendance_date)
        query += " ORDER BY attendance_date DESC"
        self.mycursor.execute(query, tuple(values))
        attendance_records = self.mycursor.fetchall()
        for record in attendance_records:
            self.mycursor.execute("SELECT * FROM enrollments WHERE school_id = %s AND enrollment_id = %s", (self.school_id, record["enrollment_id"]))
            enrollment = self.mycursor.fetchone()
            if enrollment:
                self.mycursor.execute("SELECT * FROM students WHERE school_id = %s AND student_id = %s", (self.school_id, enrollment["student_id"]))
                student = self.mycursor.fetchone()
                if student:
                    record["first_name"] = student["first_name"]
                    record["last_name"] = student["last_name"]
                    record["admission_number"] = student["admission_number"]
        return {"status": True, "message": "Attendance loaded", "data": attendance_records}

    def recordAttendance(self, enrollment_id, attendance_date, status, remarks=None):
        try:
            query = "INSERT INTO attendance (school_id, enrollment_id, attendance_date, status, remarks, recorded_by_school_user_id) VALUES (%s, %s, %s, %s, %s, %s) ON DUPLICATE KEY UPDATE status = VALUES(status), remarks = VALUES(remarks), recorded_by_school_user_id = VALUES(recorded_by_school_user_id)"
            self.mycursor.execute(query, (self.school_id, enrollment_id, attendance_date, status, remarks, self.school_user_id))
            return {"status": True, "message": "Attendance recorded successfully"}
        except Exception as error:
            return {"status": False, "message": str(error)}
