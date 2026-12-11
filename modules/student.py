from .school_module import SchoolModule


class Student(SchoolModule):
    MODULE_NAME = "Students"
    TABLES = ("students", "enrollments")
    VIEW_PERMISSION = "students.view"
    MANAGE_PERMISSION = "students.manage"
    ADMIN_ONLY = False
    READ_ONLY = False
    TABLE_VIEW_PERMISSIONS = {"students": "students.view", "enrollments": "enrollments.view"}
    TABLE_MANAGE_PERMISSIONS = {"students": "students.manage", "enrollments": "enrollments.manage"}
