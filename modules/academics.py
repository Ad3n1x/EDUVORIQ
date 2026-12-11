from .school_module import SchoolModule


class Academics(SchoolModule):
    MODULE_NAME = "Academics"
    TABLES = ("academic_sessions", "terms", "classes", "subjects", "class_subjects", "enrollments")
    VIEW_PERMISSION = "sessions.view"
    MANAGE_PERMISSION = "sessions.manage"
    ADMIN_ONLY = False
    READ_ONLY = False
    TABLE_VIEW_PERMISSIONS = {
        "academic_sessions": "sessions.view", "terms": "sessions.view",
        "classes": "classes.view", "subjects": "subjects.view",
        "class_subjects": "subjects.view", "enrollments": "enrollments.view"
    }
    TABLE_MANAGE_PERMISSIONS = {
        "academic_sessions": "sessions.manage", "terms": "sessions.manage",
        "classes": "classes.manage", "subjects": "subjects.manage",
        "class_subjects": "subjects.manage", "enrollments": "enrollments.manage"
    }
