from .school_module import SchoolModule


class Course(SchoolModule):
    MODULE_NAME = "Courses"
    TABLES = ("courses", "course_instructors", "course_enrollments")
    VIEW_PERMISSION = "courses.view"
    MANAGE_PERMISSION = "courses.manage"
    ADMIN_ONLY = False
    READ_ONLY = False
    TABLE_VIEW_PERMISSIONS = {
        "courses": "courses.view", "course_instructors": "staff.view",
        "course_enrollments": "course_enrollments.view"
    }
    TABLE_MANAGE_PERMISSIONS = {
        "courses": "courses.manage", "course_instructors": "courses.manage",
        "course_enrollments": "course_enrollments.manage"
    }
