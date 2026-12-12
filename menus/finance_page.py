from menus.accessibility_page import accessibility_page
from modules.finance import Finance


class finance_page(accessibility_page):
    def __init__(self, session):
        self.finance = Finance(session)

    def module_page(self, session=None):
        while True:
            self.accessibility("\n========== FINANCE ==========\n1. View Fees\n2. Add Fee\n3. View Invoices\n4. View Payments\n0. Back")
            option = self.get_menu_option()
            if option == "1":
                result = self.finance.viewFees()
                self.accessibility(result["message"])
                for row in result["data"]:
                    self.accessibility(str(row))
            elif option == "2":
                self.accessibility("Fee name: ")
                name = self.get_accessible_input()
                self.accessibility("Amount: ")
                amount = self.get_accessible_input()
                self.accessibility("Description: ")
                description = self.get_accessible_input()
                self.accessibility("Academic session ID (optional): ")
                session_id = self.get_accessible_input()
                self.accessibility("Term ID (optional): ")
                term_id = self.get_accessible_input()
                self.accessibility("Due date (YYYY-MM-DD, optional): ")
                due_date = self.get_accessible_input()
                result = self.finance.addFee(name, amount, description or None, session_id or None, term_id or None, due_date or None)
                self.accessibility(result["message"])
            elif option == "3":
                result = self.finance.viewInvoices()
                self.accessibility(result["message"])
                for row in result["data"]:
                    self.accessibility(str(row))
            elif option == "4":
                result = self.finance.viewPayments()
                self.accessibility(result["message"])
                for row in result["data"]:
                    self.accessibility(str(row))
            elif option == "0":
                return
            else:
                self.accessibility("Invalid option.")
