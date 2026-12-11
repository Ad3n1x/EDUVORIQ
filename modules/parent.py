from .school_module import SchoolModule


class Parent(SchoolModule):
    MODULE_NAME = "Parents"
    TABLES = ("parents", "student_parents")
    VIEW_PERMISSION = "parents.view"
    MANAGE_PERMISSION = "parents.manage"
    ADMIN_ONLY = False
    READ_ONLY = False
    TABLE_VIEW_PERMISSIONS = {"parents": "parents.view", "student_parents": "parents.view"}
    TABLE_MANAGE_PERMISSIONS = {"parents": "parents.manage", "student_parents": "parents.manage"}
