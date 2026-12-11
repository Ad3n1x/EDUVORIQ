from .school_module import SchoolModule


class Teacher(SchoolModule):
    MODULE_NAME = "Teachers"
    TABLES = ("staff", "class_subjects", "course_instructors")
    VIEW_PERMISSION = "staff.view"
    MANAGE_PERMISSION = "staff.manage"
    ADMIN_ONLY = False
    READ_ONLY = False
    TABLE_VIEW_PERMISSIONS = {
        "staff": "staff.view", "class_subjects": "subjects.view",
        "course_instructors": "staff.view"
    }
    TABLE_MANAGE_PERMISSIONS = {
        "staff": "staff.manage", "class_subjects": "subjects.manage",
        "course_instructors": "courses.manage"
    }
