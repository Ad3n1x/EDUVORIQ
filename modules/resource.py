from database import connect


class Resource:
    def __init__(self, session):
        self.conn = connect()
        self.mycursor = self.conn.cursor(dictionary=True)
        self.school_id = session["school"]["school_id"]

    def viewResources(self):
        query = "SELECT lesson_id, course_id, title, lesson_type, resource_url, status FROM lessons WHERE school_id = %s AND (resource_url IS NOT NULL OR content IS NOT NULL) ORDER BY course_id, position"
        self.mycursor.execute(query, (self.school_id,))
        return {"status": True, "message": "Learning resources loaded", "data": self.mycursor.fetchall()}
