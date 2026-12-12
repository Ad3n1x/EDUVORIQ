from database import connect


class Lms:
    def __init__(self, session):
        self.conn = connect()
        self.mycursor = self.conn.cursor(dictionary=True)
        self.school_id = session["school"]["school_id"]

    def viewLearningContent(self):
        query = "SELECT c.course_id, c.course_title, l.lesson_id, l.title, l.lesson_type, l.resource_url, l.position FROM courses c LEFT JOIN lessons l ON l.school_id = c.school_id AND l.course_id = c.course_id WHERE c.school_id = %s AND c.status = 'published' ORDER BY c.course_title, l.position"
        self.mycursor.execute(query, (self.school_id,))
        return {"status": True, "message": "Learning content loaded", "data": self.mycursor.fetchall()}

    def viewPublishedAssignments(self):
        self.mycursor.execute("SELECT * FROM assignments WHERE school_id = %s AND status = 'published' ORDER BY due_date", (self.school_id,))
        return {"status": True, "message": "Published assignments loaded", "data": self.mycursor.fetchall()}
