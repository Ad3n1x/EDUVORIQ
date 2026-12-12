from menus.accessibility_page import accessibility_page
from modules.resource import Resource


class resource_page(accessibility_page):
    def __init__(self, session):
        self.resource = Resource(session)

    def module_page(self, session=None):
        self.accessibility("\n========== LEARNING RESOURCES ==========")
        result = self.resource.viewResources()
        self.accessibility(result["message"])
        for row in result["data"]:
            self.accessibility(str(row))
        self.accessibility("Press Enter to return.")
        input()
