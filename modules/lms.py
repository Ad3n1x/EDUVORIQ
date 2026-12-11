from .school_module import SchoolModule


class Lms(SchoolModule):
    MODULE_NAME = "Learning Management"
    TABLES = ("courses", "lessons", "assignments", "submissions", "quizzes")
    VIEW_PERMISSION = "courses.view"
    MANAGE_PERMISSION = "courses.manage"
    ADMIN_ONLY = False
    READ_ONLY = False
    UNSUPPORTED_MESSAGE = None
