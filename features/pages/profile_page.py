from playwright.sync_api import Page

class ProfilePage:
    def __init__(self, page: Page):
        self.page = page
 
    
    def fill_billing_state(self, state_value :str , address_type: str):
        self.state_element = self.page.locator(f"#{address_type}_state")
        tag_name = self.state_element.evaluate("el => el.tagName.toLowerCase()")
        
        if tag_name == "select":
            self.state_element.select_option(state_value)
        else:
            self.state_element.fill(state_value)