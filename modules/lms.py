from .school_module import SchoolModule


class Lms(SchoolModule):
    MODULE_NAME = "Learning Management"
    TABLES = ("courses", "lessons", "assignments")
    VIEW_PERMISSION = "courses.view"
    MANAGE_PERMISSION = "courses.manage"
    ADMIN_ONLY = False
    READ_ONLY = False
    TABLE_VIEW_PERMISSIONS = {
        "courses": "courses.view", "lessons": "lessons.view",
        "assignments": "assignments.view"
    }
    TABLE_MANAGE_PERMISSIONS = {
        "courses": "courses.manage", "lessons": "lessons.manage",
        "assignments": "assignments.manage"
    }
