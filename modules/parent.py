from .school_module import SchoolModule


class Parent(SchoolModule):
    MODULE_NAME = "Parents"
    TABLES = ("parents", "student_parents")
    VIEW_PERMISSION = "parents.view"
    MANAGE_PERMISSION = "parents.manage"
    ADMIN_ONLY = False
    READ_ONLY = False
    UNSUPPORTED_MESSAGE = None
