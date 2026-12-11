from .school_module import SchoolModule


class Quiz(SchoolModule):
    MODULE_NAME = "Quizzes"
    TABLES = ("quizzes", "quiz_questions", "quiz_options")
    VIEW_PERMISSION = "quizzes.view"
    MANAGE_PERMISSION = "quizzes.manage"
    ADMIN_ONLY = False
    READ_ONLY = False
    UNSUPPORTED_MESSAGE = None
    TABLE_VIEW_PERMISSIONS = {"quiz_options": "quizzes.manage"}
