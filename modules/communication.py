from .school_module import SchoolModule


class Communication(SchoolModule):
    MODULE_NAME = "Communication"
    TABLES = ("announcements", "notifications")
    VIEW_PERMISSION = "announcements.view"
    MANAGE_PERMISSION = "announcements.manage"
    ADMIN_ONLY = False
    READ_ONLY = False
    UNSUPPORTED_MESSAGE = None
