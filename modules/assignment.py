from .school_module import SchoolModule


class Assignment(SchoolModule):
    MODULE_NAME = "Assignments"
    TABLES = ("assignments", "submissions")
    VIEW_PERMISSION = "assignments.view"
    MANAGE_PERMISSION = "assignments.manage"
    ADMIN_ONLY = False
    READ_ONLY = False
    UNSUPPORTED_MESSAGE = None
