from database import connect


class Lesson:
    def __init__(self, session):
        self.conn = connect()
        self.mycursor = self.conn.cursor(dictionary=True)
        self.school_id = session["school"]["school_id"]

    def viewLessons(self, course_id=None):
        query = "SELECT * FROM lessons WHERE school_id = %s"
        values = [self.school_id]
        if course_id:
            query += " AND course_id = %s"
            values.append(course_id)
        query += " ORDER BY course_id, position"
        self.mycursor.execute(query, tuple(values))
        return {"status": True, "message": "Lessons loaded", "data": self.mycursor.fetchall()}

    def addLesson(self, course_id, title, content=None, lesson_type="text", resource_url=None, position=1):
        try:
            query = "INSERT INTO lessons (school_id, course_id, title, content, lesson_type, resource_url, position) VALUES (%s, %s, %s, %s, %s, %s, %s)"
            self.mycursor.execute(query, (self.school_id, course_id, title, content, lesson_type, resource_url, position))
            return {"status": True, "message": "Lesson created successfully"}
        except Exception as error:
            return {"status": False, "message": str(error)}
