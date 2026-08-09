from playwright.sync_api import Page

class RegisterPage:
    def __init__(self, page: Page):
        self.page = page
        
        # Form Input Locators
        self.first_name_input = page.locator("input[id='customer.firstName']")
        self.last_name_input = page.locator("input[id='customer.lastName']")
        self.street_input = page.locator("input[id='customer.address.street']")
        self.city_input = page.locator("input[id='customer.address.city']")
        self.state_input = page.locator("input[id='customer.address.state']")
        self.zip_code_input = page.locator("input[id='customer.address.zipCode']")
        self.phone_input = page.locator("input[id='customer.phoneNumber']")
        self.ssn_input = page.locator("input[id='customer.ssn']")
        self.username_input = page.locator("input[id='customer.username']")
        self.password_input = page.locator("input[id='customer.password']")
        self.confirm_password_input = page.locator("input[id='repeatedPassword']")
        self.register_button = page.locator("input[value='Register']")
        
        # Assertion Locators
        self.success_title = page.locator("h1.title")
        self.success_message = page.locator("#rightPanel p")
        self.error_messages = page.locator("span.error")

    def register(self, user_data: dict):
        self.first_name_input.fill(user_data.get("first_name", "John"))
        self.last_name_input.fill(user_data.get("last_name", "Doe"))
        self.street_input.fill(user_data.get("street", "123 Main St"))
        self.city_input.fill(user_data.get("city", "Anytown"))
        self.state_input.fill(user_data.get("state", "CA"))
        self.zip_code_input.fill(user_data.get("zip_code", "12345"))
        self.phone_input.fill(user_data.get("phone", "555-0199"))
        self.ssn_input.fill(user_data.get("ssn", "000-00-0000"))
        self.username_input.fill(user_data["username"])
        self.password_input.fill(user_data["password"])
        self.confirm_password_input.fill(user_data.get("confirm_password", user_data["password"]))
        
        self.register_button.click()