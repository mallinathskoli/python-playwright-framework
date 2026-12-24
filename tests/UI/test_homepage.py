

def test_home_page_title(home_page):
    heading = home_page.get_homepage_title()
    assert heading == "Products"


def test_home_page_menu(home_page):
    item_count = home_page.get_menu_count()
    assert item_count == 5
    home_page.close_menu()













