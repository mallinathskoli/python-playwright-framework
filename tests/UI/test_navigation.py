

def test_navigate_to_url(base_page):

    base_page.navigate()

    assert(base_page.get_title()) == "Swag Labs"

    assert(base_page.get_url())== "https://www.saucedemo.com/"






















