from database import connect


class Assignment:
    def __init__(self, session):
        self.conn = connect()
        self.mycursor = self.conn.cursor(dictionary=True)
        self.school_id = session["school"]["school_id"]
        self.school_user_id = session["school_users"]["school_user_id"]

    def viewAssignments(self):
        self.mycursor.execute("SELECT * FROM assignments WHERE school_id = %s ORDER BY created_at DESC", (self.school_id,))
        return {"status": True, "message": "Assignments loaded", "data": self.mycursor.fetchall()}

    def addAssignment(self, course_id, title, description, total_marks, due_date):
        try:
            query = "INSERT INTO assignments (school_id, course_id, title, description, total_marks, due_date, created_by_school_user_id) VALUES (%s, %s, %s, %s, %s, %s, %s)"
            self.mycursor.execute(query, (self.school_id, course_id, title, description, total_marks, due_date, self.school_user_id))
            return {"status": True, "message": "Assignment created successfully"}
        except Exception as error:
            return {"status": False, "message": str(error)}

    def viewSubmissions(self, assignment_id):
        self.mycursor.execute("SELECT * FROM submissions WHERE school_id = %s AND assignment_id = %s ORDER BY submitted_at DESC", (self.school_id, assignment_id))
        return {"status": True, "message": "Submissions loaded", "data": self.mycursor.fetchall()}

    def gradeSubmission(self, submission_id, marks, feedback):
        try:
            query = "UPDATE submissions SET marks_awarded = %s, feedback = %s, graded_by_school_user_id = %s, graded_at = NOW(), status = 'graded' WHERE school_id = %s AND submission_id = %s"
            self.mycursor.execute(query, (marks, feedback, self.school_user_id, self.school_id, submission_id))
            return {"status": self.mycursor.rowcount > 0, "message": "Submission graded" if self.mycursor.rowcount else "Submission not found"}
        except Exception as error:
            return {"status": False, "message": str(error)}
