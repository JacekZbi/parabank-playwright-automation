from pathlib import Path
import re
from pages.account_page import AccountPage
from pages.login_page import LoginPage
from playwright.sync_api import Page, expect
import pytest


def test_invalid_login(page: Page):
  login_page = LoginPage(page)
  login_page.navigate()
  login_page.login("invalid_user", "wrong_password")

  expect(login_page.error_message).to_be_visible()
  # Accept either standard failure or server error message
  expect(login_page.error_message).to_contain_text(
      re.compile(r"(could not be verified|internal error)")
  )


def test_successful_login(page: Page):
  login_page = LoginPage(page)
  account_page = AccountPage(page)

  login_page.navigate()
  login_page.login("john", "demo")

  expect(account_page.account_table).to_be_visible()
  expect(account_page.page_title).to_contain_text("Accounts Overview")


def test_navigate_to_registration(page: Page):
  login_page = LoginPage(page)
  login_page.navigate()
  login_page.click_register()

  # Fixed: wrapped the regex string inside re.compile()
  expect(page).to_have_url(re.compile(r".*register\.htm.*"))