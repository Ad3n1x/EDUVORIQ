from .school_module import SchoolModule


class Staff(SchoolModule):
    MODULE_NAME = "Staff"
    TABLES = ("staff",)
    VIEW_PERMISSION = "staff.view"
    MANAGE_PERMISSION = "staff.manage"
    ADMIN_ONLY = False
    READ_ONLY = False
    UNSUPPORTED_MESSAGE = None
