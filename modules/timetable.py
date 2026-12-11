from .school_module import SchoolModule


class Timetable(SchoolModule):
    MODULE_NAME = "Timetable"
    TABLES = ()
    VIEW_PERMISSION = "classes.view"
    MANAGE_PERMISSION = None
    ADMIN_ONLY = False
    READ_ONLY = True
    UNSUPPORTED_MESSAGE = "Your current hybrid_db schema does not contain a timetable table yet. The page is ready, but timetable records need a schema design before they can be stored."
