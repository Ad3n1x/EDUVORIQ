"""School registration and profile operations."""
import re
import bcrypt
from database import connect


class School:
    def __init__(self):
        self.conn = connect()
        self.mycursor = self.conn.cursor(dictionary=True)

    @staticmethod
    def email_validation(email):
        return bool(email and re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", email.strip()))

    @staticmethod
    def _result(status, message, **extra):
        return {"status": status, "message": message, **extra}

    def registerSchool(self, school_name, password, email, phone=None, address=None, status="active"):
        if not all((school_name, password, email)):
            return self._result(False, "School name, email and password are required.")
        if not self.email_validation(email):
            return self._result(False, "Invalid email format.")
        if len(password) < 8:
            return self._result(False, "School password must contain at least 8 characters.")
        try:
            password_hash = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")
            self.mycursor.execute(
                """INSERT INTO schools
                   (school_name, email, phone, address, status, password_hash)
                   VALUES (%s, %s, %s, %s, %s, %s)""",
                (school_name.strip(), email.strip().lower(), phone, address, status, password_hash),
            )
            self.conn.commit()
            return self._result(True, "School registered successfully.", school_id=self.mycursor.lastrowid)
        except Exception as exc:
            self.conn.rollback()
            return self._result(False, str(exc))

    def selectSchool(self, school_email):
        try:
            self.mycursor.execute("SELECT * FROM schools WHERE email = %s", (school_email.strip().lower(),))
            school = self.mycursor.fetchone()
            return self._result(bool(school), "School found." if school else "School not found.", school=school)
        except Exception as exc:
            return self._result(False, str(exc))

    def updateSchool(self, school_name=None, school_code=None, email=None, phone=None,
                     address=None, status=None, current_email=None):
        """Update only supplied values. current_email identifies the existing school."""
        fields = {}
        if school_name is not None:
            fields["school_name"] = school_name.strip()
        if email is not None:
            if not self.email_validation(email):
                return self._result(False, "Invalid email format.")
            fields["email"] = email.strip().lower()
        if phone is not None:
            fields["phone"] = phone
        if address is not None:
            fields["address"] = address
        if status is not None:
            fields["status"] = status
        if not fields:
            return self._result(False, "No school information was supplied.")
        # Legacy menu calls do not yet pass a school identifier; require an explicit identifier.
        if not current_email:
            return self._result(False, "The school email identifying the record is required.")
        assignments = ", ".join(f"`{column}` = %s" for column in fields)
        try:
            self.mycursor.execute(
                f"UPDATE schools SET {assignments} WHERE email = %s",
                (*fields.values(), current_email.strip().lower()),
            )
            self.conn.commit()
            if self.mycursor.rowcount == 0:
                return self._result(False, "School not found or no information changed.")
            return self._result(True, "School updated successfully.")
        except Exception as exc:
            self.conn.rollback()
            return self._result(False, str(exc))

    def deleteSchool(self, school_email):
        try:
            self.mycursor.execute("DELETE FROM schools WHERE email = %s", (school_email.strip().lower(),))
            self.conn.commit()
            if self.mycursor.rowcount == 0:
                return self._result(False, "School not found.")
            return self._result(True, "School deleted successfully.")
        except Exception as exc:
            self.conn.rollback()
            return self._result(False, str(exc))

    def close(self):
        try:
            self.mycursor.close()
            self.conn.close()
        except Exception:
            pass
