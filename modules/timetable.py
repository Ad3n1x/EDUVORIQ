from database import connect


class Timetable:
    def __init__(self, session):
        self.conn = connect()
        self.mycursor = self.conn.cursor(dictionary=True)
        self.school_id = session["school"]["school_id"]

    def viewTimetableSetup(self):
        return {"status": False, "message": "The current hybrid_db schema does not have a timetable table yet. Timetable records cannot be saved until that table is added."}
