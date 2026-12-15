from playwright.sync_api import Page, expect


def test_case(page: Page):

    page.goto("https://www.saucedemo.com/")

    page.wait_for_timeout(3000)

    expect(page).to_have_title("Swag Labs")




