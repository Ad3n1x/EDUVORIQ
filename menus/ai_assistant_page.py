from modules.ai_assistant import AIAssistant
from menus.accessibility_page import accessibility_page


class ai_assistant_page(accessibility_page):
    def __init__(self, role=None, school_name=None, language="English"):
        self.assistant = AIAssistant(
            role=role,
            school_name=school_name,
            language=language
        )

    def chat(self):
        self.accessibility("\n========== EDUVORIQ AI ASSISTANT ==========")
        self.accessibility(
            "Ask about EDUVORIQ features, school workflows, troubleshooting, "
            "or general learning. Type 0 to return."
        )

        while True:
            self.accessibility("\nYou: ")
            question = self.get_accessible_input()
            if question.strip() == "0":
                self.accessibility("Leaving EDUVORIQ AI Assistant.")
                return

            response = self.assistant.ask(question)
            if response["status"]:
                self.accessibility("\nEDUVORIQ Assistant:")
                self.accessibility(response["message"])
            else:
                self.accessibility("\n[AI Assistant unavailable]")
                self.accessibility(response["message"])
