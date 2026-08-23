from playwright.sync_api import Page

class RegisterPage:
    def __init__(self, page: Page):
        self.page = page
        
        # Form Input Locators (using exact ID matching)
        self.first_name_input = page.locator("[id='customer.firstName']")
        self.last_name_input = page.locator("[id='customer.lastName']")
        self.street_input = page.locator("[id='customer.address.street']")
        self.city_input = page.locator("[id='customer.address.city']")
        self.state_input = page.locator("[id='customer.address.state']")
        self.zip_code_input = page.locator("[id='customer.address.zipCode']")
        self.phone_input = page.locator("[id='customer.phoneNumber']")
        self.ssn_input = page.locator("[id='customer.ssn']")
        self.username_input = page.locator("[id='customer.username']")
        self.password_input = page.locator("[id='customer.password']")
        self.confirm_password_input = page.locator("[id='repeatedPassword']")
        self.register_button = page.locator("input[value='Register']")
        
        # Result Locators
        self.success_title = page.locator("#rightPanel h1.title")
        self.success_message = page.locator("#rightPanel p")
        self.error_messages = page.locator("span.error")

    def register(self, user_data: dict):
        password = user_data.get("password", "Password123")
        confirm_password = user_data.get("confirm_password", password)

        self.first_name_input.fill(user_data.get("first_name", "Jane"))
        self.last_name_input.fill(user_data.get("last_name", "Doe"))
        self.street_input.fill(user_data.get("street", "123 Automation Way"))
        self.city_input.fill(user_data.get("city", "Techville"))
        self.state_input.fill(user_data.get("state", "CA"))
        self.zip_code_input.fill(user_data.get("zip_code", "90210"))
        self.phone_input.fill(user_data.get("phone", "5550100"))
        self.ssn_input.fill(user_data.get("ssn", "123456789"))
        self.username_input.fill(user_data["username"])
        self.password_input.fill(password)
        self.confirm_password_input.fill(confirm_password)
        
        self.register_button.click()