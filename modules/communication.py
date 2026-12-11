from .school_module import SchoolModule


class Communication(SchoolModule):
    MODULE_NAME = "Communication"
    TABLES = ("announcements", "notifications")
    VIEW_PERMISSION = "announcements.view"
    MANAGE_PERMISSION = "announcements.manage"
    ADMIN_ONLY = False
    READ_ONLY = False
    TABLE_VIEW_PERMISSIONS = {
        "announcements": "announcements.view", "notifications": "notifications.view"
    }
    TABLE_MANAGE_PERMISSIONS = {
        "announcements": "announcements.manage", "notifications": False
    }
