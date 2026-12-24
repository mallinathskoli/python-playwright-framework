import os

import pytest
from pages.Base_page import BasePage


@pytest.fixture()
def page_navigation(page):
    basepage = BasePage(page)
    basepage.navigate()
    return basepage











