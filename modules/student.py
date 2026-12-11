"""Student records and enrolment operations."""
from database import connect


class Student:
    def __init__(self):
        self.conn = connect()
        self.mycursor = self.conn.cursor(dictionary=True)

    @staticmethod
    def _result(status, message, **extra):
        return {"status": status, "message": message, **extra}

    def createStudent(self, school_id, admission_number, first_name, last_name,
                      gender, date_of_birth=None, middle_name=None, email=None,
                      phone=None, address=None, admission_date=None, status="active"):
        if not all((school_id, admission_number, first_name, last_name, gender)):
            return self._result(False, "School, admission number, first name, last name and gender are required.")
        try:
            self.mycursor.execute(
                """INSERT INTO students
                   (school_id, admission_number, first_name, last_name, middle_name,
                    gender, date_of_birth, email, phone, address, admission_date, status)
                   VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)""",
                (school_id, admission_number, first_name, last_name, middle_name,
                 gender, date_of_birth or None, email, phone, address, admission_date, status),
            )
            self.conn.commit()
            return self._result(True, "Student created successfully.", student_id=self.mycursor.lastrowid)
        except Exception as exc:
            self.conn.rollback()
            return self._result(False, str(exc))

    def getStudent(self, school_id, student_id=None, admission_number=None):
        if not student_id and not admission_number:
            return self._result(False, "Provide a student ID or admission number.")
        try:
            if student_id:
                self.mycursor.execute(
                    "SELECT * FROM students WHERE school_id=%s AND student_id=%s",
                    (school_id, student_id),
                )
            else:
                self.mycursor.execute(
                    "SELECT * FROM students WHERE school_id=%s AND admission_number=%s",
                    (school_id, admission_number),
                )
            student = self.mycursor.fetchone()
            return self._result(bool(student), "Student found." if student else "Student not found.", student=student)
        except Exception as exc:
            return self._result(False, str(exc))

    def listStudents(self, school_id, status=None, limit=100, offset=0):
        try:
            if status:
                self.mycursor.execute(
                    "SELECT * FROM students WHERE school_id=%s AND status=%s ORDER BY student_id DESC LIMIT %s OFFSET %s",
                    (school_id, status, int(limit), int(offset)),
                )
            else:
                self.mycursor.execute(
                    "SELECT * FROM students WHERE school_id=%s ORDER BY student_id DESC LIMIT %s OFFSET %s",
                    (school_id, int(limit), int(offset)),
                )
            return self._result(True, "Students retrieved.", students=self.mycursor.fetchall())
        except Exception as exc:
            return self._result(False, str(exc))

    def updateStudent(self, school_id, student_id, **changes):
        allowed = {"first_name", "last_name", "middle_name", "gender", "date_of_birth",
                   "email", "phone", "address", "admission_date", "status"}
        fields = {key: value for key, value in changes.items() if key in allowed}
        if not fields:
            return self._result(False, "No valid student fields were supplied.")
        assignments = ", ".join(f"`{key}`=%s" for key in fields)
        try:
            self.mycursor.execute(
                f"UPDATE students SET {assignments} WHERE school_id=%s AND student_id=%s",
                (*fields.values(), school_id, student_id),
            )
            self.conn.commit()
            if self.mycursor.rowcount == 0:
                return self._result(False, "Student not found or no changes made.")
            return self._result(True, "Student updated successfully.")
        except Exception as exc:
            self.conn.rollback()
            return self._result(False, str(exc))

    def setStudentParent(self, school_id, student_id, parent_id, relationship="Parent", is_primary=False):
        try:
            self.mycursor.execute(
                """INSERT INTO student_parents
                   (school_id, student_id, parent_id, relationship, is_primary)
                   VALUES (%s,%s,%s,%s,%s)""",
                (school_id, student_id, parent_id, relationship, int(bool(is_primary))),
            )
            self.conn.commit()
            return self._result(True, "Parent linked to student.")
        except Exception as exc:
            self.conn.rollback()
            return self._result(False, str(exc))

    def close(self):
        try:
            self.mycursor.close()
            self.conn.close()
        except Exception:
            pass
