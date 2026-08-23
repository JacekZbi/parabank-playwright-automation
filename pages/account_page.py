from playwright.sync_api import Page

class AccountPage:
    def __init__(self, page: Page):
        self.page = page
        self.page_title = page.get_by_role("heading", name="Accounts Overview")
        self.account_table = page.locator("#accountTable")

    def get_welcome_title(self):
        return self.page_title.inner_text()
    