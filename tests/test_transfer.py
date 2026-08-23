from playwright.sync_api import Page, expect

def test_transfer_funds(page: Page):
    page.goto("https://parabank.parasoft.com/parabank/index.htm")
    page.locator("input[name='username']").fill("john")
    page.locator("input[name='password']").fill("demo")
    page.locator("input[value='Log In']").click()

    page.get_by_role("link", name="Transfer Funds").click()

    dropdown = page.locator("#fromAccountId")
    dropdown.wait_for(state="visible")
    page.wait_for_timeout(1000)

    page.locator("#amount").fill("100")
    page.locator("input[value='Transfer']").click()

    # Verify heading inside #showResult
    expect(page.locator("#showResult h1")).to_have_text("Transfer Complete!")

    # Verify amount using the exact span ID
    expect(page.locator("#amountResult")).to_have_text("$100.00")

    # Fixed: specify .first to resolve the strict mode violation
    expect(page.locator("#showResult p").first).to_contain_text("has been transferred from account")