from database import connect


class Results:
    def __init__(self, session):
        self.conn = connect()
        self.mycursor = self.conn.cursor(dictionary=True)
        self.school_id = session["school"]["school_id"]
        self.school_user_id = session["school_users"]["school_user_id"]

    def viewAssessments(self):
        self.mycursor.execute("SELECT * FROM assessments WHERE school_id = %s ORDER BY assessment_date DESC", (self.school_id,))
        return {"status": True, "message": "Assessments loaded", "data": self.mycursor.fetchall()}

    def addAssessment(self, class_id, subject_id, session_id, term_id, title, assessment_type, total_marks, assessment_date=None):
        try:
            query = "INSERT INTO assessments (school_id, class_id, subject_id, session_id, term_id, title, assessment_type, total_marks, assessment_date, created_by_school_user_id) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"
            values = (self.school_id, class_id, subject_id, session_id, term_id, title, assessment_type, total_marks, assessment_date, self.school_user_id)
            self.mycursor.execute(query, values)
            return {"status": True, "message": "Assessment created successfully"}
        except Exception as error:
            return {"status": False, "message": str(error)}

    def viewResults(self, assessment_id=None):
        query = "SELECT r.*, s.first_name, s.last_name, s.admission_number FROM results r JOIN enrollments e ON e.school_id = r.school_id AND e.enrollment_id = r.enrollment_id JOIN students s ON s.school_id = e.school_id AND s.student_id = e.student_id WHERE r.school_id = %s"
        values = [self.school_id]
        if assessment_id:
            query += " AND r.assessment_id = %s"
            values.append(assessment_id)
        query += " ORDER BY s.last_name, s.first_name"
        self.mycursor.execute(query, tuple(values))
        return {"status": True, "message": "Results loaded", "data": self.mycursor.fetchall()}

    def enterResult(self, class_id, assessment_id, enrollment_id, marks, grade=None, remarks=None):
        try:
            query = "INSERT INTO results (school_id, class_id, assessment_id, enrollment_id, marks_obtained, grade, remarks, entered_by_school_user_id) VALUES (%s, %s, %s, %s, %s, %s, %s, %s) ON DUPLICATE KEY UPDATE marks_obtained = VALUES(marks_obtained), grade = VALUES(grade), remarks = VALUES(remarks), entered_by_school_user_id = VALUES(entered_by_school_user_id)"
            values = (self.school_id, class_id, assessment_id, enrollment_id, marks, grade, remarks, self.school_user_id)
            self.mycursor.execute(query, values)
            return {"status": True, "message": "Result saved successfully"}
        except Exception as error:
            return {"status": False, "message": str(error)}
