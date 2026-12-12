from database import connect


class Course:
    def __init__(self, session):
        self.conn = connect()
        self.mycursor = self.conn.cursor(dictionary=True)
        self.school_id = session["school"]["school_id"]
        self.school_user_id = session["school_users"]["school_user_id"]

    def viewCourses(self):
        self.mycursor.execute("SELECT * FROM courses WHERE school_id = %s ORDER BY created_at DESC", (self.school_id,))
        return {"status": True, "message": "Courses loaded", "data": self.mycursor.fetchall()}

    def addCourse(self, title, description=None, class_id=None, subject_id=None):
        try:
            query = "INSERT INTO courses (school_id, class_id, subject_id, course_title, description, created_by_school_user_id) VALUES (%s, %s, %s, %s, %s, %s)"
            self.mycursor.execute(query, (self.school_id, class_id, subject_id, title, description, self.school_user_id))
            return {"status": True, "message": "Course created successfully"}
        except Exception as error:
            return {"status": False, "message": str(error)}
