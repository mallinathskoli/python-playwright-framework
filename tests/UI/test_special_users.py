import pytest
from playwright.sync_api import expect
from conftest import login_page, inventory
from pages.Inventory_page import InventoryPage
from pages.Product_page import ProductPage
from testdata import login_data
from testdata.login_data import LOCKED_OUT_USER
from testdata.shop_data import BACKPACK, PRODUCTS
from locators.login_locators import LoginLocators

@pytest.mark.ui
def test_locked_user(base_page, login_page):
    base_page.navigate()
    login_page.login(LoginLocators.USERNAME,
                     login_data.LOCKED_OUT_USER["username"],
                     LoginLocators.PASSWORD,
                     login_data.LOCKED_OUT_USER["password"],
                     LoginLocators.LOGIN_BUTTON)
    error_message = login_page.page.locator(LoginLocators.ERROR)
    expect(error_message).to_have_text(LOCKED_OUT_USER['error'])

@pytest.mark.ui
def test_problem_user_images(login_page, base_page):
    base_page.navigate()

    login_page.login(
        LoginLocators.USERNAME,
        login_data.PROBLEM_USER["username"],
        LoginLocators.PASSWORD,
        login_data.PROBLEM_USER["password"],
        LoginLocators.LOGIN_BUTTON
    )

    inventory = InventoryPage(login_page.page)

    expect(inventory.page_title).to_have_text("Products")

    expect(inventory.product_images).to_have_count(6)

    image_sources = inventory.all_image_sources()

    assert len(image_sources) == 6


@pytest.mark.xfail(
    reason="problem_user: Remove button does not restore Add to cart"
)
@pytest.mark.ui
def test_problem_user_add_remove_cart(login_page, base_page, inventory):
    base_page.navigate()

    login_page.login(
        LoginLocators.USERNAME,
        login_data.PROBLEM_USER["username"],
        LoginLocators.PASSWORD,
        login_data.PROBLEM_USER["password"],
        LoginLocators.LOGIN_BUTTON
    )

    inventory.add(BACKPACK)
    expect(inventory.cart_badge).to_have_text("1")

    inventory.remove(BACKPACK)
    expect(inventory.cart_badge).to_have_count(0)


@pytest.mark.parametrize("name", PRODUCTS)
@pytest.mark.ui
@pytest.mark.xfail(reason="Expected failure for problem_user")
def test_problem_user_product_detail_mismatch(
        name, problem_user_page
):
    inventory = InventoryPage(problem_user_page)
    product_page = ProductPage(problem_user_page)

    expect(inventory.page_title).to_be_visible()

    inventory.open_product(name)

    expect(product_page.page.locator(
        "[data-test='back-to-products']"
    )).to_be_visible()

    expect(product_page.name).to_have_text(name)


@pytest.mark.ui
def test_performance_user_inventory(login_page, base_page, inventory, home_page):
    base_page.navigate()

    login_page.login(
        LoginLocators.USERNAME,
        login_data.PERFORMANCE_GLITCH_USER["username"],
        LoginLocators.PASSWORD,
        login_data.PERFORMANCE_GLITCH_USER["password"],
        LoginLocators.LOGIN_BUTTON
    )
    expect(home_page.get_homepage_title()).to_have_text(
        "Products",
        timeout=15000
    )
    expect(home_page.get_homepage_title()).to_have_text("Products")

    expect(inventory.get_all_items()).to_have_count(6)

@pytest.mark.ui
def test_performance_user_add_to_cart(login_page, base_page, inventory):
    base_page.navigate()

    login_page.login(
        LoginLocators.USERNAME,
        login_data.PERFORMANCE_GLITCH_USER["username"],
        LoginLocators.PASSWORD,
        login_data.PERFORMANCE_GLITCH_USER["password"],
        LoginLocators.LOGIN_BUTTON
    )

    inventory.add(BACKPACK)
    expect(inventory.cart_badge).to_have_text("1")

@pytest.mark.ui
def test_visual_user_images_and_layout(
        login_page, base_page, inventory, home_page
):
    base_page.navigate()

    login_page.login(
        LoginLocators.USERNAME,
        login_data.VISUAL_USER["username"],
        LoginLocators.PASSWORD,
        login_data.VISUAL_USER["password"],
        LoginLocators.LOGIN_BUTTON
    )

    expect(home_page.get_homepage_title()).to_have_text(
        "Products",
        timeout=15000
    )

    expect(home_page.get_homepage_title()).to_have_text("Products")

    expect(inventory.items).to_have_count(6)

    # Verify 6 product images
    expect(inventory.product_images).to_have_count(6)

    # Collect image URLs
    image_sources = inventory.all_image_sources()

    # Verify images are unique
    assert len(set(image_sources)) == 6

@pytest.mark.ui
def test_visual_user_sorting(login_page, base_page, inventory, home_page
                             ):
    base_page.navigate()

    login_page.login(
        LoginLocators.USERNAME,
        login_data.VISUAL_USER["username"],
        LoginLocators.PASSWORD,
        login_data.VISUAL_USER["password"],
        LoginLocators.LOGIN_BUTTON
    )

    inventory.sort_by("az")

    expect(inventory.sort_dropdown).to_have_value("az")

    actual_names = inventory.all_names()

    assert actual_names == sorted(PRODUCTS)
