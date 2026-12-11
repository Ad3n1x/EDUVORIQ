from .school_module import SchoolModule


class Results(SchoolModule):
    MODULE_NAME = "Assessments and Results"
    TABLES = ("assessments", "results")
    VIEW_PERMISSION = "results.view"
    MANAGE_PERMISSION = "results.manage"
    ADMIN_ONLY = False
    READ_ONLY = False
    UNSUPPORTED_MESSAGE = None
