from .school_module import SchoolModule


class Finance(SchoolModule):
    MODULE_NAME = "Finance"
    TABLES = ("fees", "fee_invoices", "payments")
    VIEW_PERMISSION = "fees.view"
    MANAGE_PERMISSION = "fees.manage"
    ADMIN_ONLY = False
    READ_ONLY = False
    UNSUPPORTED_MESSAGE = None
    TABLE_VIEW_PERMISSIONS = {"fee_invoices": "invoices.view", "payments": "payments.view"}
    TABLE_MANAGE_PERMISSIONS = {"fee_invoices": "invoices.manage", "payments": "payments.manage"}
