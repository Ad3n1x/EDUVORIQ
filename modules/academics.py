from database import connect


class Academics:
    def __init__(self, session):
        self.conn = connect()
        self.mycursor = self.conn.cursor(dictionary=True)
        self.school_id = session["school"]["school_id"]

    def viewSessions(self):
        self.mycursor.execute("SELECT * FROM academic_sessions WHERE school_id = %s ORDER BY start_date DESC", (self.school_id,))
        return {"status": True, "message": "Academic sessions loaded", "data": self.mycursor.fetchall()}

    def addSession(self, name, start_date, end_date):
        try:
            self.mycursor.execute("INSERT INTO academic_sessions (school_id, session_name, start_date, end_date) VALUES (%s, %s, %s, %s)", (self.school_id, name, start_date, end_date))
            return {"status": True, "message": "Academic session added successfully"}
        except Exception as error:
            return {"status": False, "message": str(error)}

    def viewTerms(self):
        self.mycursor.execute("SELECT * FROM terms WHERE school_id = %s ORDER BY term_number", (self.school_id,))
        terms = self.mycursor.fetchall()
        for term in terms:
            self.mycursor.execute("SELECT * FROM academic_sessions WHERE school_id = %s AND session_id = %s", (self.school_id, term["session_id"]))
            session = self.mycursor.fetchone()
            if session:
                term["session_name"] = session["session_name"]
        return {"status": True, "message": "Terms loaded", "data": terms}

    def addTerm(self, session_id, name, number, start_date, end_date):
        try:
            query = "INSERT INTO terms (school_id, session_id, term_name, term_number, start_date, end_date) VALUES (%s, %s, %s, %s, %s, %s)"
            self.mycursor.execute(query, (self.school_id, session_id, name, number, start_date, end_date))
            return {"status": True, "message": "Term added successfully"}
        except Exception as error:
            return {"status": False, "message": str(error)}
