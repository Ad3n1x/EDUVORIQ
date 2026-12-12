from database import connect


class Lms:
    def __init__(self, session):
        self.conn = connect()
        self.mycursor = self.conn.cursor(dictionary=True)
        self.school_id = session["school"]["school_id"]

    def viewLearningContent(self):
        self.mycursor.execute("SELECT * FROM courses WHERE school_id = %s AND status = 'published' ORDER BY course_title", (self.school_id,))
        courses = self.mycursor.fetchall()
        learning_content = []
        for course in courses:
            self.mycursor.execute("SELECT * FROM lessons WHERE school_id = %s AND course_id = %s ORDER BY position", (self.school_id, course["course_id"]))
            lessons = self.mycursor.fetchall()
            if lessons:
                for lesson in lessons:
                    learning_content.append({"course_id": course["course_id"], "course_title": course["course_title"], "lesson_id": lesson["lesson_id"], "title": lesson["title"], "lesson_type": lesson["lesson_type"], "resource_url": lesson["resource_url"], "position": lesson["position"]})
            else:
                learning_content.append({"course_id": course["course_id"], "course_title": course["course_title"], "lesson_id": None, "title": None, "lesson_type": None, "resource_url": None, "position": None})
        return {"status": True, "message": "Learning content loaded", "data": learning_content}

    def viewPublishedAssignments(self):
        self.mycursor.execute("SELECT * FROM assignments WHERE school_id = %s AND status = 'published' ORDER BY due_date", (self.school_id,))
        return {"status": True, "message": "Published assignments loaded", "data": self.mycursor.fetchall()}
