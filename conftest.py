import pytest
from playwright.sync_api import Page
from pages.practice_form import PracticeFormPage
from utils.constans.navigations import NavigationHelper  # ייבוא מחלקת הניווט


@pytest.fixture
def form_page(page: Page):
    # 1. שימוש ב-NavigationHelper כדי להגיע לאתר
    navigator = NavigationHelper(page)
    navigator.go_to_practice_form()

    # 2. יצירה והחזרה של ה-Page Object
    practice_page = PracticeFormPage(page)
    return practice_page
