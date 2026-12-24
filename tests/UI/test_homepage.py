

def test_home_page(login_page, home_page):

    heading = home_page.get_homepage_title()

    assert heading == "Products"

