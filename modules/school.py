from database import connect
import re

conn = connect()

class School:
    def __init__(self):
        self.conn = conn
        self.mycursor = self.conn.cursor(dictionary=True)
    
    def email_validation(self, email):
        pattern = r"^[\w\.]+@[\w\.]+\.[\w]{2,}"
        if re.match(pattern, email):
            return True
        else:
            return False
   
    def registerSchool(self, school_name, password, email, phone, address, status):
        try:
            if not all([school_name, password, email, phone, address, status]):
                return {"status": False, "message": "All fields are required"}
            if not self.email_validation(email):
                return {"status": False, "message": "Invalid email format"}
            import uuid
            school_code = "EDU-" + uuid.uuid4().hex[:8].upper()
            query = """
                INSERT INTO schools
                (school_name, school_code, email, phone, address, status)
                VALUES (%s, %s, %s, %s, %s, %s)
            """
            self.mycursor.execute(query, (school_name, school_code, email, phone, address, status))
            self.conn.commit()
            return {"status": True, "message": "School registered successfully"}
        except Exception as error:
            return {"status": False, "message": str(error)}



    def selectSchool(self,school_email):
        try:
            query = "SELECT * FROM schools where email = %s"
            values = (school_email,)
            self.mycursor.execute(query,values)
            return {
                "status" : True,
                "message" : "School Has Been Found"
            }
        except Exception as e:
            return {
                "status" : False,
                "message" : str(e)
            }
    
    def updateSchool(self,school_name = None,school_code = None,email = None,phone = None,address = None,status = None):
        try:
            email_valid = self.email_validation(email)
            if not email_valid:
                return {
                    "status" : False,
                    "message" : "Invalid email format"
                }
            query = "UPDATE schools SET school_name = %s, school_code = %s, email = %s, phone = %s, address = %s, status = %s WHERE school_name = %s"
            values = (school_name,school_code,email,phone,address,status,school_name)
            self.mycursor.execute(query,values)
            return {
                "status" : True,
                "message" : "School Updated Successfully"
            }
        except Exception as e:
            return {
                "status" : False,
                "message" : str(e)
            }
    
    def deleteSchool(self,school_email):
        try:
            query = "DELETE FROM schools WHERE email = %s"
            values = (school_email,)
            self.mycursor.execute(query,values)
            return {
                "status" : True,
                "message" : "School Deleted Successfully"
            }
        except Exception as e:
            return {
                "status" : False,
                "message" : str(e)
            }
    

    
