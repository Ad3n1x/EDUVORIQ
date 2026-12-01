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
   
    def registerSchool(self,school_name,password,email,phone,address,status):
        try:
            if not school_name or not password or not email or not phone or not address or not status:
                return {
                    "status" : False,
                    "message" : "All fields are required"
                }
            email_valid = self.email_validation(email)
            if not email_valid:
                return {
                    "status" : False,
                    "message" : "Invalid email format"
                }
            query = "INSERT INTO schools VALUES(%s,%s,%s,%s,%s,%s)"
            values = (school_name,password,email,phone,address,status)
            self.mycursor.execute(query,values)
            return {
                "status" : True,
                "message": "School registered successfully"
            }
        except Exception as e:
            return {
                "status": False,
                "message" : str(e)
            }



    def selectSchool(self,school_email):
        try:
            query = "SELECT * FROM schools where school_email = %s"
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
            query = "DELETE FROM schools WHERE school_email = %s"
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
    

    
