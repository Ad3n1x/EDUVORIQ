from menus.accessibility_page import accessibility_page


class ModulePage(accessibility_page):
    """Shared, school-scoped menu workflow for EDUVORIQ modules."""

    MODULE_CLASS = None

    def __init__(self, session=None):
        self.session = session or {}
        self.module = self.MODULE_CLASS(self.session)

    def _show(self, message):
        self.accessibility(message)

    def _display_records(self, records):
        if not records:
            self._show("No records found.")
            return
        for index, record in enumerate(records, start=1):
            details = []
            for key, value in record.items():
                if key in ("password_hash",):
                    continue
                if value is not None:
                    details.append(f"{key.replace('_', ' ').title()}: {value}")
            self._show(f"{index}. " + " | ".join(details))

    def _table_columns(self, table):
        return self.module._columns(table)

    @staticmethod
    def _normalize_field(name, value):
        boolean_fields = {
            "is_current", "is_primary", "is_correct", "is_required",
            "shuffle_questions", "shuffle_options"
        }
        if name in boolean_fields:
            answer = str(value).strip().casefold()
            if answer in ("yes", "y", "true", "1"):
                return "1"
            if answer in ("no", "n", "false", "0"):
                return "0"
        return value

    def _create(self, table):
        columns = self._table_columns(table)
        data = {}
        generated = {
            "school_id", "created_at", "updated_at", "recorded_at",
            "entered_at", "assigned_at", "submitted_at", "graded_at",
            "started_at", "read_at", "last_login", "payment_date"
        }
        actor_fields = {
            "created_by_school_user_id", "recorded_by_school_user_id",
            "entered_by_school_user_id", "received_by_school_user_id",
            "assigned_by_school_user_id", "graded_by_school_user_id"
        }
        for column in columns:
            name = column["Field"]
            extra = str(column.get("Extra", "")).lower()
            if "auto_increment" in extra or name in generated or name in actor_fields:
                continue
            if name == "school_id":
                continue
            if column.get("Default") is not None:
                continue
            required = column.get("Null") == "NO"
            field_type = column.get("Type", "")
            prompt = f"Enter {name.replace('_', ' ')}"
            if field_type:
                prompt += f" [{field_type}]"
            if name in {"is_current", "is_primary", "is_correct", "is_required",
                        "shuffle_questions", "shuffle_options"}:
                prompt += " (yes/no or 1/0)"
            elif not required:
                prompt += " (optional)"
            self._show(prompt + ": ")
            value = self.get_accessible_input()
            if value or required:
                data[name] = self._normalize_field(name, value)
        response = self.module.create_record(table, data)
        self._show(response["message"])

    def _update(self, table):
        columns = self._table_columns(table)
        primary_keys = self.module._primary_keys(columns)
        if len(primary_keys) != 1:
            self._show("This table uses a combined key. Direct editing is not available here.")
            return
        self._show(f"Enter {primary_keys[0].replace('_', ' ')}: ")
        record_id = self.get_accessible_input()
        editable = [
            column["Field"] for column in columns
            if column["Field"] not in (
                primary_keys[0], "school_id", "created_at", "updated_at",
                "created_by_school_user_id", "recorded_by_school_user_id",
                "entered_by_school_user_id"
            )
            and "auto_increment" not in str(column.get("Extra", "")).lower()
        ]
        self._show("Editable fields: " + ", ".join(editable))
        self._show("Enter the field name to update: ")
        field = self.get_accessible_input().strip()
        if field not in editable:
            self._show("Invalid field.")
            return
        field_type = next(
            (column.get("Type", "") for column in columns if column["Field"] == field),
            ""
        )
        self._show(f"Enter new value for {field.replace('_', ' ')} [{field_type}]: ")
        value = self._normalize_field(field, self.get_accessible_input())
        response = self.module.update_record(table, record_id, {field: value})
        self._show(response["message"])

    def _delete(self, table):
        columns = self._table_columns(table)
        primary_keys = self.module._primary_keys(columns)
        if len(primary_keys) != 1:
            self._show("This table uses a combined key. Direct deletion is not available here.")
            return
        self._show(f"Enter {primary_keys[0].replace('_', ' ')} to delete: ")
        record_id = self.get_accessible_input()
        self._show("Confirm deletion? Type YES to continue: ")
        confirm = self.get_accessible_input().strip().upper()
        if confirm != "YES":
            self._show("Deletion cancelled.")
            return
        response = self.module.delete_record(table, record_id)
        self._show(response["message"])

    def _table_menu(self, table):
        can_view = self.module.has_table_permission(table, manage=False)
        can_manage = (
            not self.module.READ_ONLY
            and self.module.has_table_permission(table, manage=True)
        )
        if not can_view and not can_manage:
            self._show("You do not have permission to access this section.")
            return
        while True:
            self._show(f"\n========== {table.replace('_', ' ').upper()} ==========")
            self._show("1. View records")
            if can_manage:
                self._show("2. Add record")
                self._show("3. Update record")
                self._show("4. Delete record")
            self._show("0. Back")
            self._show("Choose an option: ")
            option = self.get_menu_option()
            if option == "0":
                return
            if option == "1" and can_view:
                response = self.module.list_records(table)
                if response["status"]:
                    self._display_records(response["records"])
                else:
                    self._show(response["message"])
            elif option == "2" and can_manage:
                self._create(table)
            elif option == "3" and can_manage:
                self._update(table)
            elif option == "4" and can_manage:
                self._delete(table)
            else:
                self._show("Invalid option or insufficient permission.")

    def _report_menu(self):
        response = self.module.report_summary()
        self._show(response["message"])
        if response["status"]:
            for label, total in response["summary"]:
                self._show(f"{label}: {total}")

    def module_page(self, session=None):
        if session is not None:
            self.session = session
            self.module = self.MODULE_CLASS(session)
        if self.module.UNSUPPORTED_MESSAGE:
            self._show(self.module.UNSUPPORTED_MESSAGE)
            return
        if self.MODULE_CLASS.__name__ == "Reports":
            if not self.module.has_permission():
                self._show("You do not have permission to view reports.")
                return
            self._report_menu()
            return
        if not self.MODULE_CLASS.TABLES:
            self._show("No database table is configured for this module yet.")
            return
        while True:
            self._show(f"\n========== {self.MODULE_CLASS.MODULE_NAME.upper()} ==========")
            available = []
            for table in self.MODULE_CLASS.TABLES:
                if (
                    self.module.has_table_permission(table, manage=False)
                    or self.module.has_table_permission(table, manage=True)
                ):
                    available.append(table)
            if not available:
                self._show("No sections are available for your assigned role.")
                return
            for index, table in enumerate(available, start=1):
                self._show(f"{index}. {table.replace('_', ' ').title()}")
            self._show("0. Back")
            self._show("Choose a section: ")
            choice = self.get_menu_option()
            if choice == "0":
                return
            if not str(choice).isdigit() or not 1 <= int(choice) <= len(available):
                self._show("Invalid option.")
                continue
            self._table_menu(available[int(choice) - 1])
