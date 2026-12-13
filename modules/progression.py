from database import connect


class Progression:
    def __init__(self, session):
        self.conn = connect()
        self.mycursor = self.conn.cursor(dictionary=True)
        self.school_id = session["school"]["school_id"]
        self.school_user_id = session.get("school_users", {}).get("school_user_id")

    def viewCurrentEnrollments(self, class_id=None, session_id=None):
        query = """
            SELECT e.enrollment_id, e.student_id, s.admission_number,
                   s.first_name, s.last_name, c.class_name, c.class_code,
                   a.session_name, e.enrollment_date, e.status
            FROM enrollments e
            INNER JOIN students s
                ON s.school_id = e.school_id AND s.student_id = e.student_id
            INNER JOIN classes c
                ON c.school_id = e.school_id AND c.class_id = e.class_id
            INNER JOIN academic_sessions a
                ON a.school_id = e.school_id AND a.session_id = e.session_id
            WHERE e.school_id = %s AND e.status = 'active'
        """
        values = [self.school_id]
        if class_id:
            query += " AND e.class_id = %s"
            values.append(class_id)
        if session_id:
            query += " AND e.session_id = %s"
            values.append(session_id)
        query += " ORDER BY c.class_name, s.last_name, s.first_name"
        try:
            self.mycursor.execute(query, tuple(values))
            return {"status": True, "message": "Current enrollments loaded", "data": self.mycursor.fetchall()}
        except Exception as error:
            return {"status": False, "message": str(error), "data": []}

    def viewStudentsWithoutEnrollment(self):
        try:
            query = """
                SELECT s.student_id, s.admission_number, s.first_name, s.last_name
                FROM students s
                LEFT JOIN enrollments e
                    ON e.school_id = s.school_id
                    AND e.student_id = s.student_id
                    AND e.status = 'active'
                WHERE s.school_id = %s AND s.status = 'active'
                    AND e.enrollment_id IS NULL
                ORDER BY s.last_name, s.first_name
            """
            self.mycursor.execute(query, (self.school_id,))
            return {"status": True, "message": "Students without an active enrollment loaded", "data": self.mycursor.fetchall()}
        except Exception as error:
            return {"status": False, "message": str(error), "data": []}

    def viewClasses(self):
        try:
            self.mycursor.execute(
                "SELECT class_id, class_name, class_code FROM classes WHERE school_id = %s AND status = 'active' ORDER BY class_name",
                (self.school_id,)
            )
            return {"status": True, "message": "Active classes loaded", "data": self.mycursor.fetchall()}
        except Exception as error:
            return {"status": False, "message": str(error), "data": []}

    def viewSessions(self):
        try:
            self.mycursor.execute(
                "SELECT session_id, session_name, start_date, end_date, status FROM academic_sessions WHERE school_id = %s AND status IN ('upcoming', 'active') ORDER BY start_date DESC",
                (self.school_id,)
            )
            return {"status": True, "message": "Available academic sessions loaded", "data": self.mycursor.fetchall()}
        except Exception as error:
            return {"status": False, "message": str(error), "data": []}

    def _validateDestination(self, class_id, session_id):
        self.mycursor.execute(
            "SELECT class_id FROM classes WHERE school_id = %s AND class_id = %s AND status = 'active'",
            (self.school_id, class_id)
        )
        if not self.mycursor.fetchone():
            raise ValueError("The selected class does not exist or is inactive.")

        self.mycursor.execute(
            "SELECT session_id FROM academic_sessions WHERE school_id = %s AND session_id = %s AND status IN ('upcoming', 'active')",
            (self.school_id, session_id)
        )
        if not self.mycursor.fetchone():
            raise ValueError("The selected academic session does not exist or is already completed.")

    def _writeAudit(self, action, enrollment_id, description):
        self.mycursor.execute(
            """
            INSERT INTO audit_logs
                (school_id, actor_type, school_user_id, action, module, record_id, description)
            VALUES (%s, 'school_user', %s, %s, 'student_progression', %s, %s)
            """,
            (self.school_id, self.school_user_id, action, enrollment_id, description)
        )

    def enrollStudent(self, student_id, class_id, session_id):
        try:
            self.conn.start_transaction()
            self._validateDestination(class_id, session_id)
            self.mycursor.execute(
                "SELECT student_id, admission_number, first_name, last_name, status FROM students WHERE school_id = %s AND student_id = %s FOR UPDATE",
                (self.school_id, student_id)
            )
            student = self.mycursor.fetchone()
            if not student or student["status"] != "active":
                raise ValueError("Student not found or student record is not active.")

            self.mycursor.execute(
                "SELECT enrollment_id FROM enrollments WHERE school_id = %s AND student_id = %s AND status = 'active' FOR UPDATE",
                (self.school_id, student_id)
            )
            if self.mycursor.fetchone():
                raise ValueError("This student already has an active enrollment. Use promotion or repetition instead.")

            self.mycursor.execute(
                "INSERT INTO enrollments (school_id, student_id, class_id, session_id, enrollment_date, status) VALUES (%s, %s, %s, %s, CURDATE(), 'active')",
                (self.school_id, student_id, class_id, session_id)
            )
            enrollment_id = self.mycursor.lastrowid
            self._writeAudit(
                "student_enrolled", enrollment_id,
                "Initial enrollment created for student {0} ({1}) in class {2}, session {3}.".format(
                    student["admission_number"], student["student_id"], class_id, session_id
                )
            )
            self.conn.commit()
            return {"status": True, "message": "Student enrolled successfully. Previous academic records, if any, were not changed.", "enrollment_id": enrollment_id}
        except Exception as error:
            self.conn.rollback()
            return {"status": False, "message": str(error)}

    def _moveEnrollment(self, enrollment, class_id, session_id, action):
        if int(enrollment["session_id"]) == int(session_id):
            raise ValueError("A student cannot have two enrollments in the same academic session.")

        self.mycursor.execute(
            "SELECT enrollment_id FROM enrollments WHERE school_id = %s AND student_id = %s AND status = 'active' AND enrollment_id != %s FOR UPDATE",
            (self.school_id, enrollment["student_id"], enrollment["enrollment_id"])
        )
        if self.mycursor.fetchone():
            raise ValueError("This student has another active enrollment. Resolve it before progressing this student.")

        self.mycursor.execute(
            "UPDATE enrollments SET status = 'completed' WHERE school_id = %s AND enrollment_id = %s AND status = 'active'",
            (self.school_id, enrollment["enrollment_id"])
        )
        if self.mycursor.rowcount != 1:
            raise ValueError("The source enrollment is no longer active. Refresh and try again.")

        self.mycursor.execute(
            "INSERT INTO enrollments (school_id, student_id, class_id, session_id, enrollment_date, status) VALUES (%s, %s, %s, %s, CURDATE(), 'active')",
            (self.school_id, enrollment["student_id"], class_id, session_id)
        )
        new_enrollment_id = self.mycursor.lastrowid
        description = (
            "{0} moved from class {1}, session {2} to class {3}, session {4}. "
            "Previous enrollment ID: {5}; new enrollment ID: {6}."
        ).format(
            action, enrollment["class_id"], enrollment["session_id"],
            class_id, session_id, enrollment["enrollment_id"], new_enrollment_id
        )
        self._writeAudit(action.lower().replace(" ", "_"), new_enrollment_id, description)
        return new_enrollment_id

    def progressStudent(self, enrollment_id, class_id, session_id, repeat=False):
        try:
            self.conn.start_transaction()
            self._validateDestination(class_id, session_id)
            self.mycursor.execute(
                """
                SELECT e.enrollment_id, e.student_id, e.class_id, e.session_id,
                       s.admission_number, s.status AS student_status
                FROM enrollments e
                INNER JOIN students s
                    ON s.school_id = e.school_id AND s.student_id = e.student_id
                WHERE e.school_id = %s AND e.enrollment_id = %s AND e.status = 'active'
                FOR UPDATE
                """,
                (self.school_id, enrollment_id)
            )
            enrollment = self.mycursor.fetchone()
            if not enrollment:
                raise ValueError("Active enrollment not found.")
            if enrollment["student_status"] != "active":
                raise ValueError("This student's record is not active.")
            if repeat and int(class_id) != int(enrollment["class_id"]):
                raise ValueError("Repeating a class must keep the same class.")
            if not repeat and int(class_id) == int(enrollment["class_id"]):
                raise ValueError("For the same class, choose repetition instead of promotion.")

            new_id = self._moveEnrollment(
                enrollment, class_id, session_id,
                "Class repeated" if repeat else "Student promoted"
            )
            self.conn.commit()
            return {
                "status": True,
                "message": "Student {0} successfully. The previous enrollment and its results and attendance remain preserved.".format(
                    "repeated in the class" if repeat else "promoted"
                ),
                "enrollment_id": new_id
            }
        except Exception as error:
            self.conn.rollback()
            return {"status": False, "message": str(error)}

    def promoteClass(self, source_class_id, source_session_id, target_class_id, target_session_id):
        try:
            self.conn.start_transaction()
            self._validateDestination(target_class_id, target_session_id)
            if int(source_session_id) == int(target_session_id):
                raise ValueError("Choose a different academic session for promotion.")
            if int(source_class_id) == int(target_class_id):
                raise ValueError("Bulk promotion must move students to a different class.")

            self.mycursor.execute(
                """
                SELECT e.enrollment_id, e.student_id, e.class_id, e.session_id,
                       s.admission_number, s.status AS student_status
                FROM enrollments e
                INNER JOIN students s
                    ON s.school_id = e.school_id AND s.student_id = e.student_id
                WHERE e.school_id = %s AND e.class_id = %s
                    AND e.session_id = %s AND e.status = 'active'
                    AND s.status = 'active'
                ORDER BY e.enrollment_id
                FOR UPDATE
                """,
                (self.school_id, source_class_id, source_session_id)
            )
            enrollments = self.mycursor.fetchall()
            if not enrollments:
                raise ValueError("No active students were found in the selected source class and session.")

            for enrollment in enrollments:
                self._moveEnrollment(enrollment, target_class_id, target_session_id, "Student promoted")

            self.conn.commit()
            return {
                "status": True,
                "message": "{0} students promoted successfully. All previous enrollments and academic records were preserved.".format(len(enrollments)),
                "count": len(enrollments)
            }
        except Exception as error:
            self.conn.rollback()
            return {"status": False, "message": str(error), "count": 0}

    def viewStudentHistory(self, student_id):
        try:
            self.mycursor.execute(
                """
                SELECT e.enrollment_id, e.enrollment_date, e.status,
                       c.class_name, c.class_code, a.session_name,
                       a.start_date, a.end_date, al.action AS progression_action,
                       al.description AS progression_note
                FROM enrollments e
                INNER JOIN classes c
                    ON c.school_id = e.school_id AND c.class_id = e.class_id
                INNER JOIN academic_sessions a
                    ON a.school_id = e.school_id AND a.session_id = e.session_id
                LEFT JOIN audit_logs al
                    ON al.school_id = e.school_id AND al.record_id = e.enrollment_id
                    AND al.module = 'student_progression'
                WHERE e.school_id = %s AND e.student_id = %s
                ORDER BY a.start_date, e.enrollment_date, e.enrollment_id
                """,
                (self.school_id, student_id)
            )
            history = self.mycursor.fetchall()
            if not history:
                return {"status": True, "message": "No academic enrollment history was found for this student.", "data": []}
            return {"status": True, "message": "Academic history loaded", "data": history}
        except Exception as error:
            return {"status": False, "message": str(error), "data": []}

    def viewStudentTranscript(self, student_id):
        try:
            self.mycursor.execute(
                """
                SELECT s.admission_number, s.first_name, s.last_name,
                       a.session_name, c.class_name, sub.subject_name,
                       ass.title AS assessment, ass.assessment_type,
                       t.term_name, r.marks_obtained, ass.total_marks,
                       r.grade, r.remarks, r.entered_at
                FROM students s
                INNER JOIN enrollments e
                    ON e.school_id = s.school_id AND e.student_id = s.student_id
                INNER JOIN classes c
                    ON c.school_id = e.school_id AND c.class_id = e.class_id
                INNER JOIN academic_sessions a
                    ON a.school_id = e.school_id AND a.session_id = e.session_id
                INNER JOIN results r
                    ON r.school_id = e.school_id AND r.enrollment_id = e.enrollment_id
                INNER JOIN assessments ass
                    ON ass.school_id = r.school_id AND ass.assessment_id = r.assessment_id
                INNER JOIN subjects sub
                    ON sub.school_id = ass.school_id AND sub.subject_id = ass.subject_id
                INNER JOIN terms t
                    ON t.school_id = ass.school_id AND t.session_id = ass.session_id
                    AND t.term_id = ass.term_id
                WHERE s.school_id = %s AND s.student_id = %s
                ORDER BY a.start_date, ass.term_id, sub.subject_name, ass.assessment_date
                """,
                (self.school_id, student_id)
            )
            records = self.mycursor.fetchall()
            return {
                "status": True,
                "message": "Transcript loaded" if records else "No result records were found for this student.",
                "data": records
            }
        except Exception as error:
            return {"status": False, "message": str(error), "data": []}
