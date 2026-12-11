from .school_module import SchoolModule


class Student(SchoolModule):
    MODULE_NAME = "Students"
    TABLES = ("students", "enrollments")
    VIEW_PERMISSION = "students.view"
    MANAGE_PERMISSION = "students.manage"
    ADMIN_ONLY = False
    READ_ONLY = False
    UNSUPPORTED_MESSAGE = None
