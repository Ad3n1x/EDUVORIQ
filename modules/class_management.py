from .school_module import SchoolModule


class ClassManagement(SchoolModule):
    MODULE_NAME = "Class Management"
    TABLES = ("classes", "class_subjects")
    VIEW_PERMISSION = "classes.view"
    MANAGE_PERMISSION = "classes.manage"
    ADMIN_ONLY = False
    READ_ONLY = False
    TABLE_VIEW_PERMISSIONS = {"classes": "classes.view", "class_subjects": "subjects.view"}
    TABLE_MANAGE_PERMISSIONS = {"classes": "classes.manage", "class_subjects": "subjects.manage"}
