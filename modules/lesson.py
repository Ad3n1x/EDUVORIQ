from .school_module import SchoolModule


class Lesson(SchoolModule):
    MODULE_NAME = "Lessons"
    TABLES = ("lessons",)
    VIEW_PERMISSION = "lessons.view"
    MANAGE_PERMISSION = "lessons.manage"
    ADMIN_ONLY = False
    READ_ONLY = False
    UNSUPPORTED_MESSAGE = None
