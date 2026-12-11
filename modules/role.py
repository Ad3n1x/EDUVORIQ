from .school_module import SchoolModule


class Role(SchoolModule):
    MODULE_NAME = "Roles"
    TABLES = ("roles", "user_roles")
    VIEW_PERMISSION = None
    MANAGE_PERMISSION = None
    ADMIN_ONLY = True
    READ_ONLY = False
    UNSUPPORTED_MESSAGE = None
