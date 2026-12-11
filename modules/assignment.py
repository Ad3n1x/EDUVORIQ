from .school_module import SchoolModule


class Assignment(SchoolModule):
    MODULE_NAME = "Assignments"
    TABLES = ("assignments", "submissions")
    VIEW_PERMISSION = "assignments.view"
    MANAGE_PERMISSION = "assignments.manage"
    ADMIN_ONLY = False
    READ_ONLY = False
    TABLE_VIEW_PERMISSIONS = {
        "assignments": "assignments.view", "submissions": "assignments.grade"
    }
    TABLE_MANAGE_PERMISSIONS = {
        "assignments": "assignments.manage", "submissions": "assignments.grade"
    }
