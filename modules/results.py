from .school_module import SchoolModule


class Results(SchoolModule):
    MODULE_NAME = "Assessments and Results"
    TABLES = ("assessments", "results")
    VIEW_PERMISSION = "assessments.view"
    MANAGE_PERMISSION = "assessments.manage"
    ADMIN_ONLY = False
    READ_ONLY = False
    TABLE_VIEW_PERMISSIONS = {
        "assessments": "assessments.view", "results": "results.view"
    }
    TABLE_MANAGE_PERMISSIONS = {
        "assessments": "assessments.manage", "results": "results.manage"
    }
