from .school_module import SchoolModule


class Quiz(SchoolModule):
    MODULE_NAME = "Quizzes"
    TABLES = ("quizzes", "quiz_questions", "quiz_options", "quiz_attempts", "quiz_answers")
    VIEW_PERMISSION = "quizzes.view"
    MANAGE_PERMISSION = "quizzes.manage"
    ADMIN_ONLY = False
    READ_ONLY = False
    UNSUPPORTED_MESSAGE = None
