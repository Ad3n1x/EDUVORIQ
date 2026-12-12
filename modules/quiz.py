from database import connect


class Quiz:
    def __init__(self, session):
        self.conn = connect()
        self.mycursor = self.conn.cursor(dictionary=True)
        self.school_id = session["school"]["school_id"]
        self.school_user_id = session["school_users"]["school_user_id"]

    def viewQuizzes(self):
        self.mycursor.execute("SELECT * FROM quizzes WHERE school_id = %s ORDER BY created_at DESC", (self.school_id,))
        return {"status": True, "message": "Quizzes loaded", "data": self.mycursor.fetchall()}

    def addQuiz(self, course_id, title, description=None, instructions=None, duration_minutes=None, total_marks=0, pass_marks=0):
        try:
            query = "INSERT INTO quizzes (school_id, course_id, created_by_school_user_id, title, description, instructions, duration_minutes, total_marks, pass_marks) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)"
            values = (self.school_id, course_id, self.school_user_id, title, description, instructions, duration_minutes, total_marks, pass_marks)
            self.mycursor.execute(query, values)
            return {"status": True, "message": "Quiz created successfully"}
        except Exception as error:
            return {"status": False, "message": str(error)}

    def viewQuestions(self, quiz_id):
        self.mycursor.execute("SELECT * FROM quiz_questions WHERE school_id = %s AND quiz_id = %s ORDER BY position", (self.school_id, quiz_id))
        return {"status": True, "message": "Questions loaded", "data": self.mycursor.fetchall()}
