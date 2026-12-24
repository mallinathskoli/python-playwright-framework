

def test_navigate_to_url(page_navigation):

    page_navigation.navigate()

    assert(page_navigation.get_title()) == "Swag Labs"

    assert(page_navigation.get_url())== "https://www.saucedemo.com/"






















