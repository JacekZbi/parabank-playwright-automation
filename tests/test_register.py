import uuid
import pytest
from playwright.sync_api import Page, expect
from pages.login_page import LoginPage
from pages.register_page import RegisterPage

def test_successful_registration(page: Page):
    login_page = LoginPage(page)
    register_page = RegisterPage(page)
    
    unique_username = f"user_{uuid.uuid4().hex[:8]}"
    
    login_page.navigate()
    login_page.click_register()
    
    register_page.register({
        "first_name": "Jane",
        "last_name": "Doe",
        "street": "123 Automation Way",
        "city": "Techville",
        "state": "CA",
        "zip_code": "90210",
        "phone": "5550100",
        "ssn": "123456789",
        "username": unique_username,
        "password": "Password123",
        "confirm_password": "Password123"
    })
    
    # Target the heading inside #rightPanel specifically
    expect(register_page.success_title).to_contain_text(f"Welcome {unique_username}")
    expect(register_page.success_message).to_contain_text("Your account was created successfully.")

def test_registration_password_mismatch(page: Page):
    login_page = LoginPage(page)
    register_page = RegisterPage(page)
    
    unique_username = f"user_{uuid.uuid4().hex[:8]}"
    
    login_page.navigate()
    login_page.click_register()
    
    register_page.register({
        "username": unique_username,
        "password": "Password123",
        "confirm_password": "MismatchPassword"
    })
    
    expect(page.locator("#repeatedPassword\\.errors")).to_have_text("Passwords did not match.")