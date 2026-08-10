# קובץ: navigations.py
from playwright.sync_api import Page


class URLs:
    BASE_URL = "https://demoqa.com"
    PRACTICE_FORM = f"{BASE_URL}/automation-practice-form"


class NavigationHelper:
    def __init__(self, page: Page):
        self.page = page

    def go_to_practice_form(self):
        self.page.goto(URLs.PRACTICE_FORM)
