from database import connect


class Student:
    def __init__(self):
        self.conn = connect()
        self.mycursor = self.conn.cursor(dictionary=True)

    def registerStudent(self, school_name, first_name):
        """Student registration logic is not implemented yet."""
        raise NotImplementedError(
            "registerStudent() needs the student table fields and registration flow."
        )
