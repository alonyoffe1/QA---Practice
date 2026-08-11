import pytest
import allure
from playwright.sync_api import Page
from pages.practice_form import PracticeFormPage
from utils.constans.navigations import NavigationHelper  # ייבוא מחלקת הניווט
from contextlib import contextmanager

# 1. An invisible global list to hold errors during a test
_soft_errors = []

@pytest.fixture
def form_page(page: Page):
    # 1. שימוש ב-NavigationHelper כדי להגיע לאתר
    navigator = NavigationHelper(page)
    navigator.go_to_practice_form()

    # 2. יצירה והחזרה של ה-Page Object
    practice_page = PracticeFormPage(page)
    return practice_page

@contextmanager
def custom_soft_step(step_name: str):
    try:
        with allure.step(step_name):
            yield
    except Exception as e:
        # Save the error quietly
        _soft_errors.append(f"Step '{step_name}' failed: {str(e)}")

# 3. MONKEY-PATCH: Inject our function directly into the allure library
allure.soft_step = custom_soft_step

# 4. Create an automatic watcher (autouse=True means it runs without you asking)
@pytest.fixture(autouse=True)
def _handle_soft_steps():
    # Setup: Clear the invisible list before the test starts
    _soft_errors.clear()
    
    yield # Let the test run
    
    # Teardown: After the test finishes, check if anything was caught
    if _soft_errors:
        formatted_errors = "\n".join(_soft_errors)
        _soft_errors.clear() # Clean up
        raise AssertionError(f"Test failed with soft step errors:\n{formatted_errors}")
