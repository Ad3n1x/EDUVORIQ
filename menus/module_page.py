from menus.accessibility_page import accessibility_page


class ModulePage(accessibility_page):
    MODULE_CLASS = None

    def __init__(self, session=None):
        self.session = session or {}
        self.module = self.MODULE_CLASS(self.session)

    def _say(self, message):
        self.accessibility(message)

    def _choose_table(self):
        tables = self.module.TABLES
        if len(tables) == 1:
            return tables[0]
        self._say("\n" + self.module.MODULE_NAME.upper())
        for index, table in enumerate(tables, start=1):
            self._say(f"{index}. {table.replace('_', ' ').title()}")
        self._say("0. Back")
        self._say("Choose a section: ")
        choice = self.get_menu_option()
        if choice == "0":
            return None
        try:
            index = int(choice) - 1
            return tables[index] if 0 <= index < len(tables) else None
        except (TypeError, ValueError):
            return None

    def _show_records(self, table):
        response = self.module.list_records(table)
        self._say(response["message"])
        for record in response.get("records", []):
            visible = [f"{key}: {value}" for key, value in record.items()
                       if key != "school_id" and value is not None]
            self._say(" | ".join(visible))
        if response["status"] and not response.get("records"):
            self._say("No records found.")

    def _collect_fields(self, table):
        columns = self.module._columns(table)
        primary = self.module._primary_key(columns)
        data = {}
        self._say("Enter record information. Leave optional fields blank.")
        for column in columns:
            name = column["Field"]
            if name == "school_id" or "auto_increment" in str(column.get("Extra", "")):
                continue
            if name in ("created_at", "updated_at", "assigned_at", "recorded_at",
                        "submitted_at", "graded_at", "entered_at",
                        "created_by_school_user_id", "recorded_by_school_user_id",
                        "entered_by_school_user_id", "received_by_school_user_id",
                        "assigned_by_school_user_id"):
                continue
            required = column.get("Null") == "NO" and column.get("Default") is None
            prompt = name.replace("_", " ").title()
            self._say(prompt + (" (required): " if required else ": "))
            value = self.get_accessible_input()
            if required and not value:
                self._say(prompt + " is required.")
                return None
            data[name] = value
        return data

    def _create(self, table):
        data = self._collect_fields(table)
        if data is not None:
            self._say(self.module.create_record(table, data)["message"])

    def _update(self, table):
        self._say("Enter the record ID to update: ")
        record_id = self.get_accessible_input()
        if not record_id.isdigit():
            self._say("Record ID must be a number.")
            return
        data = self._collect_fields(table)
        if data is not None:
            self._say(self.module.update_record(table, record_id, data)["message"])

    def _delete(self, table):
        self._show_records(table)
        self._say("Enter the record ID to delete: ")
        record_id = self.get_accessible_input()
        if not record_id.isdigit():
            self._say("Record ID must be a number.")
            return
        self._say("Confirm deletion? Type YES to continue: ")
        if self.get_accessible_input().strip().casefold() != "yes":
            self._say("Deletion cancelled.")
            return
        self._say(self.module.delete_record(table, record_id)["message"])

    def module_page(self, session=None):
        if session is not None:
            self.session = session
            self.module = self.MODULE_CLASS(session)
        if self.module.UNSUPPORTED_MESSAGE:
            self._say(self.module.UNSUPPORTED_MESSAGE)
            return
        if not self.module.has_permission():
            self._say("You do not have permission to access this module.")
            return
        if self.module.READ_ONLY and not self.module.TABLES:
            response = self.module.report_summary()
            self._say(response["message"])
            for label, total in response.get("summary", []):
                self._say(f"{label}: {total}")
            return
        while True:
            self._say(f"\n========== {self.module.MODULE_NAME.upper()} ==========")
            self._say("1. View records")
            can_manage = not self.module.READ_ONLY and self.module.has_permission(manage=True)
            if can_manage:
                self._say("2. Add record")
                self._say("3. Update record")
                self._say("4. Delete record")
            self._say("0. Back")
            self._say("Enter option: ")
            option = self.get_menu_option()
            if option == "0":
                return
            if option not in ("1", "2", "3", "4"):
                self._say("Invalid option.")
                continue
            if option != "1" and not can_manage:
                self._say("You do not have permission to change records.")
                continue
            table = self._choose_table()
            if table is None:
                continue
            if not self.module.has_table_permission(table):
                self._say("You do not have permission to view this section.")
                continue
            if option != "1" and not self.module.has_table_permission(table, manage=True):
                self._say("You do not have permission to change records in this section.")
                continue
            if option == "1":
                self._show_records(table)
            elif option == "2":
                self._create(table)
            elif option == "3":
                self._update(table)
            elif option == "4":
                self._delete(table)
