from database import connect
import re


class SchoolModule:
    """School-scoped database operations shared by EDUVORIQ modules."""

    MODULE_NAME = "Module"
    TABLES = ()
    VIEW_PERMISSION = None
    MANAGE_PERMISSION = None
    ADMIN_ONLY = False
    READ_ONLY = False
    UNSUPPORTED_MESSAGE = None
    TABLE_VIEW_PERMISSIONS = {}
    TABLE_MANAGE_PERMISSIONS = {}

    def __init__(self, session=None):
        self.conn = connect()
        self.cursor = self.conn.cursor(dictionary=True)
        self.session = session or {}
        self.school = self.session.get("school") or {}
        self.school_user = self.session.get("school_users") or {}
        self.active_role = self.session.get("active_role") or {}
        self.school_id = self.school.get("school_id")
        self.role_id = self.active_role.get("role_id")
        self.role_name = str(self.active_role.get("role_name", "")).casefold()

    @staticmethod
    def _identifier(value):
        if not isinstance(value, str) or not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", value):
            raise ValueError("Invalid database identifier.")
        return chr(96) + value + chr(96)

    def _table_allowed(self, table):
        if table not in self.TABLES:
            raise ValueError("This table is not available in this module.")
        return self._identifier(table)

    def _columns(self, table):
        self._table_allowed(table)
        self.cursor.execute("SHOW COLUMNS FROM " + self._identifier(table))
        return self.cursor.fetchall()

    def _primary_keys(self, columns):
        return [column["Field"] for column in columns if column.get("Key") == "PRI"]

    def _primary_key(self, columns):
        keys = self._primary_keys(columns)
        if not keys:
            raise ValueError("No primary key is defined for this table.")
        return keys[0]

    def has_permission(self, permission_code=None, manage=False):
        if self.ADMIN_ONLY:
            return self.role_name in ("administrator", "admin", "principal")
        if self.role_name in ("administrator", "admin", "principal"):
            return True
        code = permission_code or (self.MANAGE_PERMISSION if manage else self.VIEW_PERMISSION)
        if not code or not self.role_id:
            return False
        self.cursor.execute(
            """SELECT 1 FROM role_permissions rp
               JOIN permissions p ON p.permission_id = rp.permission_id
               WHERE rp.role_id = %s AND p.permission_code = %s LIMIT 1""",
            (self.role_id, code)
        )
        return self.cursor.fetchone() is not None

    def has_table_permission(self, table, manage=False):
        if self.role_name in ("student", "parent") and table in {
            "students", "enrollments", "attendance", "results", "fee_invoices",
            "payments", "submissions", "quiz_attempts", "quiz_answers",
            "quiz_answer_options", "course_enrollments"
        }:
            return False
        if manage:
            code = self.TABLE_MANAGE_PERMISSIONS.get(table, self.MANAGE_PERMISSION)
            if code is False:
                return False
        else:
            code = self.TABLE_VIEW_PERMISSIONS.get(table, self.VIEW_PERMISSION)
        return self.has_permission(code, manage=manage)

    @staticmethod
    def _school_filter(columns):
        return any(column["Field"] == "school_id" for column in columns)

    def list_records(self, table, limit=20):
        try:
            columns = self._columns(table)
            scoped = self._school_filter(columns)
            if scoped and not self.school_id:
                return {"status": False, "message": "School context is missing.", "records": []}
            query = "SELECT * FROM " + self._identifier(table)
            values = ()
            if scoped:
                query += " WHERE school_id = %s"
                values = (self.school_id,)
            if table == "notifications":
                school_user_id = self.school_user.get("school_user_id")
                if not school_user_id:
                    return {"status": False, "message": "School account context is missing.", "records": []}
                query += " AND school_user_id = %s"
                values += (school_user_id,)
            elif table == "announcements" and self.role_id:
                query += " AND (target_role_id IS NULL OR target_role_id = %s)"
                values += (self.role_id,)
            query += " ORDER BY " + self._identifier(self._primary_key(columns)) + " DESC LIMIT %s"
            self.cursor.execute(query, values + (int(limit),))
            return {"status": True, "message": "Records loaded.", "records": self.cursor.fetchall()}
        except Exception as error:
            return {"status": False, "message": str(error), "records": []}

    def create_record(self, table, data):
        try:
            columns = self._columns(table)
            available = {column["Field"]: column for column in columns}
            payload = {}
            if self._school_filter(columns):
                if not self.school_id:
                    return {"status": False, "message": "School context is missing."}
                payload["school_id"] = self.school_id
            actor_id = self.school_user.get("school_user_id")
            for actor_field in ("created_by_school_user_id", "recorded_by_school_user_id",
                                "entered_by_school_user_id", "received_by_school_user_id",
                                "assigned_by_school_user_id", "graded_by_school_user_id"):
                if actor_field in available and actor_id and actor_field not in data:
                    data[actor_field] = actor_id
            for name, value in data.items():
                if name not in available or name == "school_id":
                    continue
                if value != "":
                    payload[name] = value
                elif available[name].get("Null") == "YES":
                    payload[name] = None
            required = [
                column["Field"] for column in columns
                if column["Field"] not in payload
                and column.get("Null") == "NO"
                and column.get("Default") is None
                and "auto_increment" not in str(column.get("Extra", ""))
                and not (column.get("Key") == "PRI" and column["Field"] == "school_id")
            ]
            if required:
                return {"status": False, "message": "Required fields missing: " + ", ".join(required)}
            if not payload:
                return {"status": False, "message": "No values were supplied."}
            names = list(payload)
            query = ("INSERT INTO " + self._identifier(table) + " (" +
                     ", ".join(self._identifier(name) for name in names) + ") VALUES (" +
                     ", ".join(["%s"] * len(names)) + ")")
            self.cursor.execute(query, tuple(payload[name] for name in names))
            self.conn.commit()
            return {"status": True, "message": "Record created successfully.", "record_id": self.cursor.lastrowid}
        except Exception as error:
            return {"status": False, "message": str(error)}

    def update_record(self, table, record_id, data):
        try:
            columns = self._columns(table)
            keys = self._primary_keys(columns)
            if len(keys) != 1:
                return {"status": False, "message": "This table uses a combined key. Use its dedicated relationship workflow; direct editing is disabled here."}
            primary = keys[0]
            available = {column["Field"] for column in columns}
            updates = {name: value for name, value in data.items()
                       if name in available and name not in (primary, "school_id") and value != ""}
            if not updates:
                return {"status": False, "message": "No changes were supplied."}
            query = "UPDATE " + self._identifier(table) + " SET "
            query += ", ".join(self._identifier(name) + " = %s" for name in updates)
            query += " WHERE " + self._identifier(primary) + " = %s"
            values = list(updates.values()) + [record_id]
            if self._school_filter(columns):
                query += " AND school_id = %s"
                values.append(self.school_id)
            self.cursor.execute(query, tuple(values))
            self.conn.commit()
            return {"status": self.cursor.rowcount > 0,
                    "message": "Record updated successfully." if self.cursor.rowcount > 0 else "No matching record was updated."}
        except Exception as error:
            return {"status": False, "message": str(error)}

    def delete_record(self, table, record_id):
        try:
            columns = self._columns(table)
            keys = self._primary_keys(columns)
            if len(keys) != 1:
                return {"status": False, "message": "This table uses a combined key. Direct deletion is disabled here."}
            query = "DELETE FROM " + self._identifier(table) + " WHERE " + self._identifier(keys[0]) + " = %s"
            values = [record_id]
            if self._school_filter(columns):
                query += " AND school_id = %s"
                values.append(self.school_id)
            self.cursor.execute(query, tuple(values))
            self.conn.commit()
            return {"status": self.cursor.rowcount > 0,
                    "message": "Record deleted successfully." if self.cursor.rowcount > 0 else "No matching record was deleted."}
        except Exception as error:
            return {"status": False, "message": "Could not delete record. It may be linked to other records. " + str(error)}

    def report_summary(self):
        if not self.school_id:
            return {"status": False, "message": "School context is missing.", "summary": []}
        tables = ("students", "staff", "parents", "classes", "subjects", "courses",
                  "attendance", "results", "fee_invoices", "payments")
        summary = []
        try:
            for table in tables:
                self.cursor.execute("SELECT COUNT(*) AS total FROM " + self._identifier(table) + " WHERE school_id = %s",
                                     (self.school_id,))
                summary.append((table.replace("_", " ").title(), (self.cursor.fetchone() or {}).get("total", 0)))
            return {"status": True, "message": "School summary loaded.", "summary": summary}
        except Exception as error:
            return {"status": False, "message": str(error), "summary": []}
