from config.config import BaseUrl, login_title


def test_navigate_to_url(base_page):
    base_page.navigate()
    assert(base_page.get_title()) == login_title
    assert(base_page.get_url())== BaseUrl






















