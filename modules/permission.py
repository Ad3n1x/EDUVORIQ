from .school_module import SchoolModule


class Permission(SchoolModule):
    MODULE_NAME = "Permissions"
    TABLES = ("permissions", "role_permissions")
    VIEW_PERMISSION = None
    MANAGE_PERMISSION = None
    ADMIN_ONLY = True
    READ_ONLY = False
    UNSUPPORTED_MESSAGE = None
