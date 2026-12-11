from .school_module import SchoolModule


class Academics(SchoolModule):
    MODULE_NAME = "Academics"
    TABLES = ("academic_sessions", "terms", "enrollments")
    VIEW_PERMISSION = "sessions.view"
    MANAGE_PERMISSION = "sessions.manage"
    ADMIN_ONLY = False
    READ_ONLY = False
    UNSUPPORTED_MESSAGE = None
