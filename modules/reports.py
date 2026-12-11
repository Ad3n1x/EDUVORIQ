from .school_module import SchoolModule


class Reports(SchoolModule):
    MODULE_NAME = "Reports"
    TABLES = ()
    VIEW_PERMISSION = "results.view"
    MANAGE_PERMISSION = None
    ADMIN_ONLY = False
    READ_ONLY = True
    UNSUPPORTED_MESSAGE = None
