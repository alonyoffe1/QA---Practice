from playwright.sync_api import Page, expect
from pages.practice_form import PracticeFormPage
from utils.constans.constans import FormLocators


def test_fill_form_correctly(form_page: PracticeFormPage) -> None:
    # 1. יצירת מופע של ה-Page Object
    # form_page = PracticeFormPage(page)

    # 2. שימוש במתודות שבנינו
    # form_page.navigate()

    form_page.set_first_name(fname="alon")
    form_page.set_last_name(lname="yoffe")
    form_page.set_email(email="alonyoffe1@gmail.com")
    form_page.set_mobile(phone="0548086672")
    form_page.set_gender(gender="male")

    form_page.set_date_of_birth(year="1988")
    form_page.set_subject(subject_name="Maths")
    form_page.set_hobbies(hobbies=["sports", "reading"])
    form_page.set_picture(file_path=FormLocators.FILE_PATH)

    form_page.set_current_address(address="Some address")
    form_page.set_state(state="NCR")
    form_page.set_city(city="Delhi")

    form_page.submit_form()

    expect(form_page.modal_title).to_be_visible()


def test_fill_form_with_invalid_email(form_page: PracticeFormPage) -> None:
    # form_page = PracticeFormPage(page)
    # form_page.navigate()

    form_page.set_first_name(fname="alon")
    form_page.set_last_name(lname="yoffe")
    form_page.set_email(email="alonyoffe1gmail.com")
    form_page.set_mobile(phone="0548086672")

    form_page.submit_form()

    expect(form_page.modal_title).to_be_hidden()
