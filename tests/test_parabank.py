import sys
import re
from pathlib import Path

# Add project root directory to Python path
sys.path.insert(0, str(Path(__file__).parent.parent.resolve()))

import pytest
from pages.login_page import LoginPage
from pages.account_page import AccountPage
from playwright.sync_api import Page, expect

def test_invalid_login(page: Page):
    """Verify error message on invalid login attempt."""
    login_page = LoginPage(page)
    login_page.navigate()
    login_page.login("invalid_user", "wrong_password")
    
    expect(login_page.error_message).to_be_visible()
    expect(login_page.error_message).to_contain_text("The username and password could not be verified.")

def test_successful_login(page: Page):
    """Verify login with default ParaBank demo credentials."""
    login_page = LoginPage(page)
    account_page = AccountPage(page)
    
    login_page.navigate()
    login_page.login("john", "demo")
    
    expect(account_page.account_table).to_be_visible()
    expect(account_page.page_title).to_contain_text("Accounts Overview")

def test_navigate_to_registration(page: Page):
    """Verify navigation from home page to the registration page."""
    login_page = LoginPage(page)
    login_page.navigate()
    login_page.click_register()
    
    # Use regex to match register.htm regardless of jsessionid appending
    expect(page).to_have_url(re.compile(r".*register\.htm.*"))