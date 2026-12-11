from .school_module import SchoolModule


class Resource(SchoolModule):
    MODULE_NAME = "Learning Resources"
    TABLES = ("lessons",)
    VIEW_PERMISSION = "lessons.view"
    MANAGE_PERMISSION = "lessons.manage"
    ADMIN_ONLY = False
    READ_ONLY = False
    TABLE_VIEW_PERMISSIONS = {"lessons": "lessons.view"}
    TABLE_MANAGE_PERMISSIONS = {"lessons": "lessons.manage"}
