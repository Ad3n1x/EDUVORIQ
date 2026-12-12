from database import connect


class Attendance:
    def __init__(self, session):
        self.conn = connect()
        self.mycursor = self.conn.cursor(dictionary=True)
        self.school_id = session["school"]["school_id"]
        self.school_user_id = session["school_users"]["school_user_id"]

    def viewAttendance(self, attendance_date=None):
        query = "SELECT a.*, s.first_name, s.last_name, s.admission_number FROM attendance a JOIN enrollments e ON e.school_id = a.school_id AND e.enrollment_id = a.enrollment_id JOIN students s ON s.school_id = e.school_id AND s.student_id = e.student_id WHERE a.school_id = %s"
        values = [self.school_id]
        if attendance_date:
            query += " AND a.attendance_date = %s"
            values.append(attendance_date)
        query += " ORDER BY a.attendance_date DESC"
        self.mycursor.execute(query, tuple(values))
        return {"status": True, "message": "Attendance loaded", "data": self.mycursor.fetchall()}

    def recordAttendance(self, enrollment_id, attendance_date, status, remarks=None):
        try:
            query = "INSERT INTO attendance (school_id, enrollment_id, attendance_date, status, remarks, recorded_by_school_user_id) VALUES (%s, %s, %s, %s, %s, %s) ON DUPLICATE KEY UPDATE status = VALUES(status), remarks = VALUES(remarks), recorded_by_school_user_id = VALUES(recorded_by_school_user_id)"
            self.mycursor.execute(query, (self.school_id, enrollment_id, attendance_date, status, remarks, self.school_user_id))
            return {"status": True, "message": "Attendance recorded successfully"}
        except Exception as error:
            return {"status": False, "message": str(error)}
