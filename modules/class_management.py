from .school_module import SchoolModule


class ClassManagement(SchoolModule):
    MODULE_NAME = "Class Management"
    TABLES = ("classes", "class_subjects")
    VIEW_PERMISSION = "classes.view"
    MANAGE_PERMISSION = "classes.manage"
    ADMIN_ONLY = False
    READ_ONLY = False
    UNSUPPORTED_MESSAGE = None
