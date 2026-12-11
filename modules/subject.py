from .school_module import SchoolModule


class Subject(SchoolModule):
    MODULE_NAME = "Subjects"
    TABLES = ("subjects", "class_subjects")
    VIEW_PERMISSION = "subjects.view"
    MANAGE_PERMISSION = "subjects.manage"
    ADMIN_ONLY = False
    READ_ONLY = False
    TABLE_VIEW_PERMISSIONS = {"subjects": "subjects.view", "class_subjects": "subjects.view"}
    TABLE_MANAGE_PERMISSIONS = {"subjects": "subjects.manage", "class_subjects": "subjects.manage"}
