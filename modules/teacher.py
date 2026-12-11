from .school_module import SchoolModule


class Teacher(SchoolModule):
    MODULE_NAME = "Teachers"
    TABLES = ("staff", "class_subjects", "course_instructors")
    VIEW_PERMISSION = "staff.view"
    MANAGE_PERMISSION = "staff.manage"
    ADMIN_ONLY = False
    READ_ONLY = False
    UNSUPPORTED_MESSAGE = None
