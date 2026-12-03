from database import connect
import re
from .school import School
import bcrypt
from typing import Any, cast
conn = connect()
class User(School):
    def __init__(self):
        self.conn = connect()
        self.mycursor = self.conn.cursor(dictionary=True)
    
    def _execute(self, query: str, params: tuple[Any, ...] | None = None) -> None:
        """Execute SQL with parameters typed for Pylance and MySQL Connector."""
        if params is None:
            self.mycursor.execute(query)
        else:
            self.mycursor.execute(query, params)

    def _fetchone(self) -> dict[str, Any] | None:
        """Return one dictionary row from the configured dictionary cursor."""
        return cast(dict[str, Any] | None, self.mycursor.fetchone())

    def _fetchall(self) -> list[dict[str, Any]]:
        """Return dictionary rows from the configured dictionary cursor."""
        return cast(list[dict[str, Any]], self.mycursor.fetchall())

    def email_validation(self, email):
        pattern = r"^[\w\.]+@[\w\.]+\.[\w]{2,}"
        email = email.strip()
        if re.match(pattern, email):
            return True
        else:
            return False

    def password_validation(self, password):
        pattern = r"(?=.*[A-Z])(?=.*[a-z])(?=.*[0-9])(?=.*[\W]).{8,}"
        
        if re.match(pattern, password):
            return True
        else:
            return False
    
 
    def registerUser(self,username,first_name,last_name,middle_name,email,phone,password):
        status = "active"
        try:
            if not username or not first_name or not last_name or not middle_name or not email or not phone or not password or not status:
                return {
                    "status" : False,
                    "message" : "All fields are required"
                }
            elif not self.email_validation(email):
                return {
                    "status" : False,
                    "message" : "Invalid email format"
                }
            elif not self.password_validation(password):
                return {
                    "status" : False,
                    "message" : "Invalid password format"
                }
            password_hash = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode("utf-8")
            query = """
            INSERT INTO users
            (username, first_name, last_name, middle_name, email, phone, password_hash, status)
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
            """
            values = (username,first_name,last_name,middle_name,email,phone,password_hash,status)
            self._execute(query,values)
            return {
                "status" : True,
                "message": "User registered successfully"
            }
        except Exception as e:
            return {
                "status": False,
                "message" : str(e)
            }
    def Login_account(self,email,password):
        try:
            query = "SELECT * FROM users WHERE email = %s"
            values = (email,)
            self._execute(query,values)
            user = cast(dict[str, Any] | None, self._fetchone())
            if user:
                stored_hash = user.get("password_hash")
                if isinstance(stored_hash, bytes):
                    stored_hash_bytes = stored_hash
                elif isinstance(stored_hash, str):
                    stored_hash_bytes = stored_hash.encode("utf-8")
                else:
                    return {
                        "status": False,
                        "message": "Stored password hash is missing or has an unsupported type"
                    }

                if bcrypt.checkpw(password.encode("utf-8"), stored_hash_bytes):
                    return {
                        "status" : True,
                        "message" : "Login successful",
                        "user": user
                    }
                else:
                    return {
                        "status": False,
                        "message" : "Inavalid Credentials"
                    }
            else: 
                return{
                    "status" : False,
                    "message" : "User not found"
                }
        except Exception as e:
            return {
                "status" : False,
                "message" : str(e)
            }
    def selectUser(self,user_email):
        try:
            query = "SELECT * FROM users where email = %s"
            values = (user_email,)
            self._execute(query,values)
            return {
                "status" : True,
                "message" : "User Has Been Found"
            }
        except Exception as e:
            return {
                "status" : False,
                "message" : str(e)
            }
    def updateUser(
        self, user, username=None, first_name=None, last_name=None,
        middle_name=None, email=None, phone=None, password=None, status=None
    ):
        """Update only the supplied user fields."""
        try:
            user_id = user.get("user_id")
            if not user_id:
                return {"status": False, "message": "User ID is missing"}

            updates = []
            values = []

            for column, value in (
                ("username", username),
                ("first_name", first_name),
                ("last_name", last_name),
                ("middle_name", middle_name),
                ("email", email),
                ("phone", phone),
                ("status", status),
            ):
                if value is not None:
                    if isinstance(value, str) and not value.strip():
                        return {"status": False, "message": f"{column.replace('_', ' ').title()} cannot be blank"}
                    if column == "email" and not self.email_validation(value):
                        return {"status": False, "message": "Invalid email format"}
                    updates.append(f"{column} = %s")
                    values.append(value.strip() if isinstance(value, str) else value)

            if password is not None:
                if not self.password_validation(password):
                    return {"status": False, "message": "Invalid password format"}
                password_hash = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()
                updates.append("password_hash = %s")
                values.append(password_hash)

            if not updates:
                return {"status": False, "message": "No changes were provided"}

            query = f"UPDATE users SET {', '.join(updates)} WHERE user_id = %s"
            values.append(user_id)
            self._execute(query, tuple(values))
            self.conn.commit()
            return {"status": True, "message": "User updated successfully"}
        except Exception as e:
            self.conn.rollback()
            return {"status": False, "message": str(e)}

    def deleteUser(self,user):
        try:
            user_id = user["user_id"]
            query = "DELETE from users WHERE user_id = %s"
            values = (user_id,)
            self._execute(query,values)
            return {
                "status" : "True",
                "message" : "User deleted Sucsessfully"
            }
        except Exception as e:
            return {
                "status" : "False",
                "message" : str(e)
            }
    
    def assignUserToSchool(self, user_name, school_email):
        try:
            query = "SELECT * FROM schools WHERE email = %s"
            self._execute(query, (school_email,))
            school = cast(dict[str, Any] | None, self._fetchone())

            if school is None:
                return {
                    "status": False,
                    "message": "School not found"
                }

            query = "SELECT * FROM users WHERE username = %s"
            self._execute(query, (user_name,))
            user = cast(dict[str, Any] | None, self._fetchone())

            if user is None:
                return {
                    "status": False,
                    "message": "User not found"
                }

            raw_user_id = user.get("user_id")
            raw_school_id = school.get("school_id")
            if raw_user_id is None or raw_school_id is None:
                return {
                    "status": False,
                    "message": "User or school record is missing its ID"
                }

            user_id = int(raw_user_id)
            school_id = int(raw_school_id)

            query = """
                INSERT INTO school_users (user_id, school_id)
                VALUES (%s, %s)
            """
            self._execute(query, (user_id, school_id))
            self.conn.commit()
            return {
                "status": True,
                "message": "User registered to school successfully"
            }
        except (TypeError, ValueError) as e:
            self.conn.rollback()
            return {
                "status": False,
                "message": f"Invalid user or school ID: {e}"
            }
        except Exception as e:
            self.conn.rollback()
            return {
                "status": False,
                "message": str(e)
            }

    def assignUserToRole(self, school_name, school_id, school_user_id, role_name):
        try:
            query = "SELECT * FROM schools WHERE school_name = %s"
            self._execute(query, (school_name,))
            school = cast(dict[str, Any] | None, self._fetchone())

            if school is None:
                return {
                    "status": False,
                    "message": "School not found"
                }

            raw_school_id = school.get("school_id")
            if raw_school_id is None:
                return {
                    "status": False,
                    "message": "School record is missing its ID"
                }
            resolved_school_id = int(raw_school_id)

            raw_school_user_id = school_user_id
            if raw_school_user_id is None:
                return {
                    "status": False,
                    "message": "School user ID is required"
                }
            resolved_school_user_id = int(raw_school_user_id)

            query = """
                SELECT school_user_id
                FROM school_users
                WHERE school_id = %s AND school_user_id = %s
            """
            self._execute(
                query,
                (resolved_school_id, resolved_school_user_id)
            )
            school_user = cast(dict[str, Any] | None, self._fetchone())

            if school_user is None:
                return {
                    "status": False,
                    "message": "User is not registered with this school"
                }

            query = "SELECT * FROM roles WHERE role_name = %s"
            self._execute(query, (role_name,))
            role = cast(dict[str, Any] | None, self._fetchone())

            if role is None:
                return {
                    "status": False,
                    "message": "Role not found"
                }

            raw_role_id = role.get("id")
            if raw_role_id is None:
                return {
                    "status": False,
                    "message": "Role record is missing its ID"
                }
            role_id = int(raw_role_id)

            query = """
                INSERT INTO user_roles (school_id, school_user_id, role_id)
                VALUES (%s, %s, %s)
            """
            self._execute(
                query,
                (resolved_school_id, resolved_school_user_id, role_id)
            )
            self.conn.commit()
            return {
                "status": True,
                "message": "User assigned to role successfully"
            }
        except (TypeError, ValueError) as e:
            self.conn.rollback()
            return {
                "status": False,
                "message": f"Invalid school, user, or role ID: {e}"
            }
        except Exception as e:
            self.conn.rollback()
            return {
                "status": False,
                "message": str(e)
            }

    def removeUserFromSchool(self, user_id, school_email):
        try:
            query = "SELECT * FROM schools WHERE email = %s"
            values = (school_email,)
            self._execute(query,values)
            school = self._fetchone()
            if school is None:
                return {
                    "status" : False,
                    "message" : "School not found"
                }
            query = "DELETE FROM school_users WHERE user_id = %s AND school_id = %s"
            values = (user_id, school["school_id"])
            self._execute(query,values)
            return {
                "status" : True,
                "message" : "User removed from school successfully"
            }
        except Exception as e:
            return {
                "status" : False,
                "message" : str(e)
            }
    
    def removeUserFromRole(self, school_name, school_user_id, role_code):
        try:
            query = "SELECT * FROM schools WHERE school_name = %s"
            values = (school_name,)
            self._execute(query,values)
            school = self._fetchone()
            if school is None:
                return {
                    "status" : False,
                    "message" : "School not found"
                }
            query = "SELECT * FROM roles WHERE role_code = %s"
            if role_code is None:
                return {
                    "status" : False,
                    "message" : "Role code is required"
                }
            values = (role_code,)
            self._execute(query,values)
            role = self._fetchone()
            if role is None:
                return {
                    "status": False,
                    "message": "Role not found"
                }
            school_id = int(school["school_id"])
            role_id = int(role["id"])
            query = "DELETE FROM user_roles WHERE school_id = %s AND school_user_id = %s AND role_id = %s"
            values = (school_id, int(school_user_id), role_id)
            self._execute(query,values)
            return {
                "status" : True,
                "message" : "User removed from role successfully"
            }
        except Exception as e:
            return {
                "status" : False,
                "message" : str(e)
            }
            
    def registerSchoolUser(self,user,school_email,Password,first_name,last_name,middle_name,gender,date_of_birth,email,phone,address,parent_email):
        try:
            query = "SELECT * FROM schools WHERE email = %s"
            values = (school_email,)
            self._execute(query,values)
            school = self._fetchone()

            if school is None:
                return {
                    "status": False,
                    "message": "School not found"
                }

            school_id = school["school_id"]
            status = "active"
            user_id = user["user_id"]

            password_valid = self.password_validation(Password)

            if not password_valid:
                return {
                    "status": False,
                    "message": "Invalid password format"
                }

            from datetime import datetime

            year = datetime.now().year

            query = """
                SELECT COUNT(*) AS total
                FROM students
                WHERE school_id = %s AND admission_number LIKE %s
            """
            values = (school_id,f"ADM/{year}/%")
            self._execute(query,values)
            result = self._fetchone()
            if result is None:
                raise RuntimeError("Could not generate the next admission number")

            total_students = int(result.get("total") or 0)
            admission_number = f"ADM/{year}/{total_students + 1:04d}"

            password_hash = bcrypt.hashpw(
                Password.encode(),
                bcrypt.gensalt()
            ).decode()

            query = """
                INSERT INTO school_users
                (school_id,user_id,status,password_hash)
                VALUES (%s,%s,%s,%s)
            """
            values = (school_id,user_id,status,password_hash)
            self._execute(query,values)

            school_user_id = self.mycursor.lastrowid

            query = """
                INSERT INTO students
                (school_id,school_user_id,admission_number,first_name,last_name,middle_name,gender,date_of_birth,email,phone,address)
                VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
            """
            values = (
                school_id,
                school_user_id,
                admission_number,
                first_name,
                last_name,
                middle_name,
                gender,
                date_of_birth,
                email,
                phone,
                address
            )
            self._execute(query,values)

            student_id = self.mycursor.lastrowid

            query = """
                INSERT INTO parents
                (school_id,email)
                VALUES (%s,%s)
            """
            values = (school_id,parent_email)
            self._execute(query,values)

            parent_id = self.mycursor.lastrowid

            query = """
                INSERT INTO student_parents
                (student_id,parent_id)
                VALUES (%s,%s)
            """
            values = (student_id,parent_id)
            self._execute(query,values)

            role_id = 5

            query = """
                INSERT INTO user_roles
                (school_id,school_user_id,role_id)
                VALUES (%s,%s,%s)
            """
            values = (school_id,school_user_id,role_id)
            self._execute(query,values)

            return {
                "status": True,
                "message": "Student registered successfully",
                "admission_number": admission_number
            }

        except Exception as e:
            return {
                "status": False,
                "message": str(e)
            }
    def loginSchoolUser(self,user,school_email,password):
        query = "SELECT * FROM schools WHERE school_email = %s"
        values = (school_email,)
        self._execute(query,values)
        school = self._fetchone()

        if school is None:
            return {
                "status": False,
                "message": "School not found"
            }

        school_id = school["school_id"]
        user_id = user["user_id"]

        if not bcrypt.checkpw(password.encode(),user["password"].encode()):
            return {
                "status": False,
                "message": "Invalid Credentials"
            }

        query = "SELECT * FROM school_users WHERE school_id = %s AND user_id = %s"
        values = (school_id,user_id)
        self._execute(query,values)
        school_users = self._fetchone()

        if school_users is None:
            return {
                "status": False,
                "message": "User not found in this school"
            }

        school_user_id = school_users["school_user_id"]

        # 4. Fetch all assigned roles
        query = """
            SELECT r.role_id, r.role_name
            FROM user_roles ur
            JOIN roles r ON ur.role_id = r.role_id
            WHERE ur.school_user_id = %s
        """

        self._execute(
            query,
            (school_user_id,)
        )

        roles = self._fetchall()

        if not roles:
            return {
                "status": False,
                "message": "No roles assigned to this school account"
            }

        # 5. Select active role
        if len(roles) == 1:
            selected_role = roles[0]

        else:
            message = "\nSELECT YOUR ROLE\n"

            for index, role in enumerate(roles, start=1):
                message += f"{index}. {role['role_name']}\n"

            while True:
                try:
                    choice = int(input(message + "\nChoose your role: "))

                    if 1 <= choice <= len(roles):
                        selected_role = roles[choice - 1]
                        break

                    return {
                        "status": False,
                        "message": "Invalid selection. Try again."
                    }

                except ValueError:
                    return {
                        "status": False,
                        "message": "Enter a valid number."
                    }

                except Exception as e:
                    return {
                        "status": False,
                        "message": str(e)
                    }

            return {
                "status": True,
                "message": "User Account Found. Logging In Now",
                "school": school,
                "school_users": school_users,
                "active_role": selected_role,
                "roles": roles
            }
    def createSchoolAdministrator(self,user,school_email,Password):
        try:
            user_id = user["user_id"]
            role_id = "1"
            query = "SELECT * FROM schools where school_email = %s"
            values = (school_email,)
            self._execute(query,values)
            school = self._fetchone()
            if school is None:
                return {
                    "status": False,
                    "message": "School not found"
                }
            school_id = int(school["school_id"])
            query = "INSERT INTO school_users values(%s,%s,%s)"
            values = (school_id,user_id,Password)
            self._execute(query,values)
            query = "SELECT * FROM school_users WHERE user_id = %s AND school_id = %s"
            value = (user_id,school_id)
            self._execute(query,value)
            school_user = self._fetchone()
            if school_user is None:
                raise RuntimeError("School user record could not be created")
            school_user_id = school_user["school_user_id"]
            role_id = "1"
            query = "INSERT INTO user_roles values (%s,%s,%s,)"
            values = (school_id,school_user_id,role_id)
            self._execute(query,values)
            return {
                "status" : "True",
                "message" : "Admin added successfully"
            }
        except Exception as e:
            return {
                "status" : "False",
                "message" : str(e)
            }
    

    def registerSchoolParent(self,user,school_email,Password,first_name,last_name,email,phone,address,occupation):
            try:
                query = "SELECT * FROM schools WHERE email = %s"
                values = (school_email,)
                self._execute(query,values)
                school = self._fetchone()

                if school is None:
                    return {
                        "status": False,
                        "message": "School not found"
                    }

                school_id = school["school_id"]
                status = "active"
                user_id = user["user_id"]

                query = """
                    SELECT * FROM parents
                    WHERE school_id = %s AND email = %s
                """
                values = (school_id,email)
                self._execute(query,values)
                parent = self._fetchone()

                if parent is None:
                    return {
                        "status": False,
                        "message": "Parent email not found. Registration not eligible"
                    }

                if parent["school_user_id"] is not None:
                    return {
                        "status": False,
                        "message": "Parent account already exists"
                    }

                password_valid = self.password_validation(Password)

                if not password_valid:
                    return {
                        "status": False,
                        "message": "Invalid password format"
                    }

                password_hash = bcrypt.hashpw(
                    Password.encode(),
                    bcrypt.gensalt()
                ).decode()

                query = """
                    INSERT INTO school_users
                    (school_id,user_id,status,password_hash)
                    VALUES (%s,%s,%s,%s)
                """
                values = (school_id,user_id,status,password_hash)
                self._execute(query,values)

                query = """
                    SELECT * FROM school_users
                    WHERE user_id = %s AND school_id = %s
                """
                values = (user_id,school_id)
                self._execute(query,values)
                school_user = self._fetchone()
                if school_user is None:
                    raise RuntimeError("School user record could not be found after registration")

                school_user_id = school_user["school_user_id"]

                query = """
                    UPDATE parents
                    SET school_user_id = %s
                    WHERE school_id = %s AND email = %s
                """
                values = (school_user_id,school_id,email)
                self._execute(query,values)

                role_id = 6

                query = """
                    INSERT INTO user_roles
                    (school_id,school_user_id,role_id)
                    VALUES (%s,%s,%s)
                """
                values = (school_id,school_user_id,role_id)
                self._execute(query,values)

                return {
                    "status": True,
                    "message": "Parent registered successfully"
                }

            except Exception as e:
                return {
                    "status": False,
                    "message": str(e)
                }

            
        