from database import connect


class Reports:
    def __init__(self, session):
        self.conn = connect()
        self.mycursor = self.conn.cursor(dictionary=True)
        self.school_id = session["school"]["school_id"]

    def schoolSummary(self):
        tables = (("Students", "students"), ("Staff", "staff"), ("Parents", "parents"),
                  ("Classes", "classes"), ("Subjects", "subjects"), ("Courses", "courses"),
                  ("Attendance records", "attendance"), ("Results", "results"),
                  ("Fee invoices", "fee_invoices"), ("Payments", "payments"))
        summary = []
        try:
            for label, table in tables:
                self.mycursor.execute("SELECT COUNT(*) AS total FROM " + table + " WHERE school_id = %s", (self.school_id,))
                summary.append((label, self.mycursor.fetchone()["total"]))
            return {"status": True, "message": "School report generated", "data": summary}
        except Exception as error:
            return {"status": False, "message": str(error), "data": []}
