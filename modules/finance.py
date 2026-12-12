from database import connect


class Finance:
    def __init__(self, session):
        self.conn = connect()
        self.mycursor = self.conn.cursor(dictionary=True)
        self.school_id = session["school"]["school_id"]

    def viewFees(self):
        self.mycursor.execute("SELECT * FROM fees WHERE school_id = %s ORDER BY created_at DESC", (self.school_id,))
        return {"status": True, "message": "Fees loaded", "data": self.mycursor.fetchall()}

    def addFee(self, name, amount, description=None, session_id=None, term_id=None, due_date=None):
        try:
            query = "INSERT INTO fees (school_id, fee_name, description, amount, session_id, term_id, due_date) VALUES (%s, %s, %s, %s, %s, %s, %s)"
            self.mycursor.execute(query, (self.school_id, name, description, amount, session_id, term_id, due_date))
            return {"status": True, "message": "Fee created successfully"}
        except Exception as error:
            return {"status": False, "message": str(error)}

    def viewInvoices(self):
        query = "SELECT fi.*, f.fee_name FROM fee_invoices fi JOIN fees f ON f.school_id = fi.school_id AND f.fee_id = fi.fee_id WHERE fi.school_id = %s ORDER BY fi.issued_at DESC"
        self.mycursor.execute(query, (self.school_id,))
        return {"status": True, "message": "Invoices loaded", "data": self.mycursor.fetchall()}

    def viewPayments(self):
        self.mycursor.execute("SELECT * FROM payments WHERE school_id = %s ORDER BY payment_date DESC", (self.school_id,))
        return {"status": True, "message": "Payments loaded", "data": self.mycursor.fetchall()}
