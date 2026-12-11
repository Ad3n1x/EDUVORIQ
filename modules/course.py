from .school_module import SchoolModule


class Course(SchoolModule):
    MODULE_NAME = "Courses"
    TABLES = ("courses", "course_instructors", "course_enrollments")
    VIEW_PERMISSION = "courses.view"
    MANAGE_PERMISSION = "courses.manage"
    ADMIN_ONLY = False
    READ_ONLY = False
    UNSUPPORTED_MESSAGE = None
