from .school_module import SchoolModule


class Quiz(SchoolModule):
    MODULE_NAME = "Quizzes"
    TABLES = (
        "quizzes", "quiz_questions", "quiz_options",
        "quiz_attempts", "quiz_answers", "quiz_answer_options"
    )
    VIEW_PERMISSION = "quizzes.view"
    MANAGE_PERMISSION = "quizzes.manage"
    ADMIN_ONLY = False
    READ_ONLY = False
    TABLE_VIEW_PERMISSIONS = {
        "quizzes": "quizzes.view",
        "quiz_questions": "quizzes.manage",
        "quiz_options": "quizzes.manage",
        "quiz_attempts": "quizzes.grade",
        "quiz_answers": "quizzes.grade",
        "quiz_answer_options": "quizzes.grade"
    }
    TABLE_MANAGE_PERMISSIONS = {
        "quizzes": "quizzes.manage",
        "quiz_questions": "quizzes.manage",
        "quiz_options": "quizzes.manage",
        "quiz_attempts": "quizzes.grade",
        "quiz_answers": "quizzes.grade",
        "quiz_answer_options": "quizzes.grade"
    }
