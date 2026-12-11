from .school_module import SchoolModule


class Attendance(SchoolModule):
    MODULE_NAME = "Attendance"
    TABLES = ("attendance",)
    VIEW_PERMISSION = "attendance.view"
    MANAGE_PERMISSION = "attendance.manage"
    ADMIN_ONLY = False
    READ_ONLY = False
    UNSUPPORTED_MESSAGE = None
