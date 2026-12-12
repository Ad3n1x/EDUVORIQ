from database import connect
import re
from .school import School
import bcrypt
conn = connect()


class User(School):
    def __init__(self):
        self.conn = connect()
        self.mycursor = self.conn.cursor(dictionary=True)

    def email_validation(self, email):
        pattern = r"^[\w\.]+@[\w\.]+\.[\w]{2,}"
        if not isinstance(email, str):
            return False
        email = email.strip()
        if re.fullmatch(pattern, email):
            return True
        else:
            return False

    def password_validation(self, password):
        if not isinstance(password, str):
            return False

        pattern = r"(?=.*[A-Z])(?=.*[a-z])(?=.*[0-9])(?=.*[\W]).{8,}"

        if re.match(pattern, password):
            return True
        else:
            return False


    @staticmethod
    def _verify_user_password(user, password):
        stored_hash = None
        if user:
            stored_hash = user["password_hash"]
        if isinstance(stored_hash, str):
            stored_hash = stored_hash.encode("utf-8")
        if not isinstance(password, str) or not isinstance(stored_hash, (bytes, bytearray)):
            return False
        try:
            return bcrypt.checkpw(password.encode("utf-8"), bytes(stored_hash))
        except ValueError:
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
            if not isinstance(password, str):
                return {"status": False, "message": "Password is required"}
            password_hash = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt())
            query = """
            INSERT INTO users
            (username, first_name, last_name, middle_name, email, phone, password_hash, status)
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
            """
            values = (username,first_name,last_name,middle_name,email,phone,password_hash,status)
            self.mycursor.execute(query,values)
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
            self.mycursor.execute(query,values)
            user = self.mycursor.fetchone()
            if user:
                if bcrypt.checkpw(password.encode(), user["password_hash"].encode()):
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
            self.mycursor.execute(query,values)
            user = self.mycursor.fetchone()
            if user is None:
                return {"status": False, "message": "User not found"}
            return {
                "status" : True,
                "message" : "User Has Been Found",
                "user": user
            }
        except Exception as e:
            return {
                "status" : False,
                "message" : str(e)
            }
    def updateUser(self,user,username = None,first_name = None,last_name = None,middle_name = None,email = None,phone = None,password = None,status = None):
        try:
            user_id = user["user_id"]
            email_valid = self.email_validation(email)
            if not email_valid:
                return {
                    "status" : False,
                    "message" : "Invalid email format"
                }
            password_valid = self.password_validation(password)
            if not password_valid:
                return {
                    "status" : False,
                    "message" : "Invalid password format"
                }
            if not isinstance(password, str):
                return {"status": False, "message": "Password is required"}
            password_hash = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt())
            query = "UPDATE users SET first_name = %s, last_name = %s, middle_name = %s, email = %s, phone = %s, password_hash = %s, status = %s WHERE user_id = %s"
            values = (first_name,last_name,middle_name,email,phone,password_hash,status,user_id)
            self.mycursor.execute(query,values)
            return {
                "status" : True,
                "message": "User updated successfully"
            }
        except Exception as e:
            return {
                "status": False,
                "message" : str(e)
            }

    def deleteUser(self,user):
        try:
            user_id = user["user_id"]
            query = "DELETE from users WHERE user_id = %s"
            values = (user_id,)
            self.mycursor.execute(query,values)
            return {
                "status" : True,
                "message" : "User deleted Successfully"
            }
        except Exception as e:
            return {
                "status" : False,
                "message" : str(e)
            }

    def assignUserToSchool(self, user_name, school_email):
        try:
            query = "SELECT * FROM schools WHERE email = %s"
            values = (school_email,)
            self.mycursor.execute(query,values)
            school = self.mycursor.fetchone()
            query = "SELECT * from users where username = %s"
            values = (user_name,)
            self.mycursor.execute(query,values)
            user = self.mycursor.fetchone()
            if not school:
                return {
                    "status" : False,
                    "message" : "School not found"
                }
            if not user:
                return {
                    "status" : False,
                    "message" : "User not found"
                }
            query = """
                INSERT INTO school_users (user_id, school_id, status)
                VALUES (%s, %s, %s)
            """
            values = (user["user_id"], school["school_id"], "active")
            self.mycursor.execute(query,values)
            return {
                "status" : True,
                "message" : "User registered to school successfully"
            }
        except Exception as e:
            return {
                "status" : False,
                "message" : str(e)
            }
    def assignUserToRole(self,school_name,school_id,school_user_id,role_name,actor_session=None):
        try:
            query = "SELECT * FROM schools WHERE school_name = %s"
            values = (school_name,)
            self.mycursor.execute(query,values)
            school = self.mycursor.fetchone()
            if school is None:
                return {"status": False, "message": "School not found"}
            if actor_session is None:
                return {"status": False, "message": "Only an Administrator or Principal can assign school roles"}
            if actor_session["school"]["school_id"] != school["school_id"]:
                return {"status": False, "message": "You cannot manage roles for another school"}
            if actor_session["active_role"]["role_code"] not in ("admin", "principal"):
                return {"status": False, "message": "Only an Administrator or Principal can assign school roles"}
            school_id = school["school_id"]
            query = "SELECT * FROM school_users WHERE school_id = %s AND school_user_id = %s"
            values = (school_id,school_user_id)
            self.mycursor.execute(query,values)
            school_user = self.mycursor.fetchone()
            if school_user is None:
                return {"status": False, "message": "School user not found"}
            query = "SELECT * FROM roles WHERE role_name = %s"
            values = (role_name,)
            self.mycursor.execute(query,values)
            role = self.mycursor.fetchone()
            if role is None:
                return {"status": False, "message": "Role not found"}
            school_user_id = school_user["school_user_id"]
            query = "INSERT INTO user_roles (school_id, school_user_id, role_id) VALUES (%s, %s, %s)"
            values = (school_id,school_user_id,role["role_id"])
            self.mycursor.execute(query,values)
            return {
                "status" : True,
                "message" : "User assigned to role successfully"
            }
        except Exception as e:
            return {
                "status" : False,
                "message" : str(e)
            }

    def removeUserFromSchool(self, user_id, school_email):
        try:
            query = "SELECT * FROM schools WHERE email = %s"
            values = (school_email,)
            self.mycursor.execute(query,values)
            school = self.mycursor.fetchone()
            if not school:
                return {
                    "status" : False,
                    "message" : "School not found"
                }
            query = "DELETE FROM school_users WHERE user_id = %s AND school_id = %s"
            values = (user_id, school["school_id"])
            self.mycursor.execute(query,values)
            return {
                "status" : True,
                "message" : "User removed from school successfully"
            }
        except Exception as e:
            return {
                "status" : False,
                "message" : str(e)
            }

    def removeUserFromRole(self, school_name, school_user_id, role_code, actor_session=None):
        try:
            query = "SELECT * FROM schools WHERE school_name = %s"
            values = (school_name,)
            self.mycursor.execute(query,values)
            school = self.mycursor.fetchone()
            if not school:
                return {
                    "status" : False,
                    "message" : "School not found"
                }
            if actor_session is None:
                return {"status": False, "message": "Only an Administrator or Principal can remove school roles"}
            if actor_session["school"]["school_id"] != school["school_id"]:
                return {"status": False, "message": "You cannot manage roles for another school"}
            if actor_session["active_role"]["role_code"] not in ("admin", "principal"):
                return {"status": False, "message": "Only an Administrator or Principal can remove school roles"}
            query = "SELECT * FROM roles WHERE role_code = %s"
            if role_code is None:
                return {
                    "status" : False,
                    "message" : "Role code is required"
                }
            values = (role_code,)
            self.mycursor.execute(query,values)
            role = self.mycursor.fetchone()
            if role is None:
                return {"status": False, "message": "Role not found"}
            school_id = school["school_id"]
            query = "DELETE FROM user_roles WHERE school_id = %s AND school_user_id = %s AND role_id = %s"
            values = (school_id, school_user_id, role["role_id"])
            self.mycursor.execute(query,values)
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
            self.mycursor.execute(query,values)
            school = self.mycursor.fetchone()

            if not school:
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
            if not self._verify_user_password(user, Password):
                return {"status": False, "message": "Enter your account password to continue"}

            from datetime import datetime

            year = datetime.now().year

            query = """
                SELECT COUNT(*) AS total
                FROM students
                WHERE school_id = %s AND admission_number LIKE %s
            """
            values = (school_id,f"ADM/{year}/%")
            self.mycursor.execute(query,values)
            result = self.mycursor.fetchone()
            if result is None or result["total"] is None:
                return {
                    "status": False,
                    "message": "Could not generate an admission number"
                }

            admission_number = f"ADM/{year}/{int(result['total']) + 1:04d}"

            query = """
                SELECT * FROM parents
                WHERE school_id = %s AND email = %s
            """
            values = (school_id,parent_email)
            self.mycursor.execute(query,values)
            parent = self.mycursor.fetchone()
            if parent is None:
                return {
                    "status": False,
                    "message": "Parent email not found. Register the parent with the school first."
                }
            parent_id = parent["parent_id"]

            query = """
                INSERT INTO school_users
                (school_id,user_id,status)
                VALUES (%s,%s,%s)
            """
            values = (school_id,user_id,status)
            self.mycursor.execute(query,values)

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
            self.mycursor.execute(query,values)

            student_id = self.mycursor.lastrowid

            query = """
                INSERT INTO student_parents
                (school_id,student_id,parent_id,relationship,is_primary)
                VALUES (%s,%s,%s,%s,%s)
            """
            values = (school_id,student_id,parent_id,"Parent",1)
            self.mycursor.execute(query,values)

            role_id = 5

            query = """
                INSERT INTO user_roles
                (school_id,school_user_id,role_id)
                VALUES (%s,%s,%s)
            """
            values = (school_id,school_user_id,role_id)
            self.mycursor.execute(query,values)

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
    def loginSchoolUser(self,user,school_email,password,accessibility=None,get_menu_option=None):
        try:
            query = "SELECT * FROM schools WHERE email = %s"
            self.mycursor.execute(query, (school_email,))
            school = self.mycursor.fetchone()

            if school is None:
                return {"status": False, "message": "School not found"}

            school_id = school["school_id"]
            user_id = user["user_id"]

            query = "SELECT * FROM school_users WHERE school_id = %s AND user_id = %s"
            self.mycursor.execute(query, (school_id, user_id))
            school_users = self.mycursor.fetchone()

            if school_users is None:
                return {"status": False, "message": "User not found in this school"}

            query = "SELECT * FROM users WHERE user_id = %s"
            self.mycursor.execute(query, (user_id,))
            account = self.mycursor.fetchone()

            if account is None:
                return {"status": False, "message": "User account not found"}

            stored_hash = account["password_hash"]
            if isinstance(stored_hash, str):
                stored_hash = stored_hash.encode("utf-8")

            if (
                not isinstance(password, str)
                or not isinstance(stored_hash, (bytes, bytearray))
                or not bcrypt.checkpw(password.encode("utf-8"), bytes(stored_hash))
            ):
                return {"status": False, "message": "Invalid Credentials"}

            school_user_id = school_users["school_user_id"]
            query = "SELECT * FROM user_roles WHERE school_id = %s AND school_user_id = %s"
            self.mycursor.execute(query, (school_id, school_user_id))
            user_roles = self.mycursor.fetchall()

            roles = []
            for user_role in user_roles:
                query = "SELECT * FROM roles WHERE role_id = %s"
                self.mycursor.execute(query, (user_role["role_id"],))
                role = self.mycursor.fetchone()
                if role:
                    roles.append(role)

            if not roles:
                return {"status": False, "message": "No roles assigned to this school account"}

            if len(roles) == 1:
                selected_role = roles[0]
            else:
                message = "\nSELECT YOUR ROLE\n"
                for index, role in enumerate(roles, start=1):
                    message += f"{index}. {role['role_name']}\n"

                while True:
                    try:
                        if accessibility and get_menu_option:
                            accessibility(message)
                            accessibility("Choose your role: ")
                            choice = int(get_menu_option())
                        else:
                            choice = int(input(message + "\nChoose your role: "))

                        if 1 <= choice <= len(roles):
                            selected_role = roles[choice - 1]
                            break

                        error_message = "Invalid selection. Try again."
                        if accessibility:
                            accessibility(error_message)
                        else:
                            print(error_message)
                    except ValueError:
                        error_message = "Enter a valid number."
                        if accessibility:
                            accessibility(error_message)
                        else:
                            print(error_message)

            return {
                "status": True,
                "message": "User Account Found. Logging In Now",
                "school": school,
                "school_users": school_users,
                "active_role": selected_role,
                "roles": roles
            }
        except Exception as e:
            return {"status": False, "message": str(e)}

    def createSchoolAdministrator(self,user,school_email,Password):
        try:
            user_id = user["user_id"]
            if not self.password_validation(Password):
                return {"status": False, "message": "Invalid password format"}
            if not self._verify_user_password(user, Password):
                return {"status": False, "message": "Enter your account password to continue"}

            query = "SELECT * FROM schools WHERE email = %s"
            values = (school_email,)
            self.mycursor.execute(query,values)
            school = self.mycursor.fetchone()
            if school is None:
                return {"status": False, "message": "School not found"}

            school_id = school["school_id"]
            query = """
                INSERT INTO school_users
                (school_id,user_id,status)
                VALUES (%s,%s,%s)
            """
            values = (school_id,user_id,"active")
            self.mycursor.execute(query,values)
            school_user_id = self.mycursor.lastrowid

            query = """
                INSERT INTO user_roles
                (school_id,school_user_id,role_id)
                VALUES (%s,%s,%s)
            """
            values = (school_id,school_user_id,1)
            self.mycursor.execute(query,values)
            return {"status": True, "message": "Admin added successfully"}
        except Exception as e:
            return {
                "status" : "False",
                "message" : str(e)
            }


    def registerSchoolParent(self,user,school_email,Password,first_name,last_name,email,phone,address,occupation):
            try:
                query = "SELECT * FROM schools WHERE email = %s"
                values = (school_email,)
                self.mycursor.execute(query,values)
                school = self.mycursor.fetchone()

                if not school:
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
                self.mycursor.execute(query,values)
                parent = self.mycursor.fetchone()

                if not parent:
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
                if not self._verify_user_password(user, Password):
                    return {"status": False, "message": "Enter your account password to continue"}

                query = """
                    INSERT INTO school_users
                    (school_id,user_id,status)
                    VALUES (%s,%s,%s)
                """
                values = (school_id,user_id,status)
                self.mycursor.execute(query,values)

                query = """
                    SELECT * FROM school_users
                    WHERE user_id = %s AND school_id = %s
                """
                values = (user_id,school_id)
                self.mycursor.execute(query,values)
                school_user = self.mycursor.fetchone()
                if school_user is None:
                    return {
                        "status": False,
                        "message": "Parent school account could not be found after creation"
                    }

                school_user_id = school_user["school_user_id"]

                query = """
                    UPDATE parents
                    SET school_user_id = %s
                    WHERE school_id = %s AND email = %s
                """
                values = (school_user_id,school_id,email)
                self.mycursor.execute(query,values)

                role_id = 6

                query = """
                    INSERT INTO user_roles
                    (school_id,school_user_id,role_id)
                    VALUES (%s,%s,%s)
                """
                values = (school_id,school_user_id,role_id)
                self.mycursor.execute(query,values)

                return {
                    "status": True,
                    "message": "Parent registered successfully"
                }

            except Exception as e:
                return {
                    "status": False,
                    "message": str(e)
                }


