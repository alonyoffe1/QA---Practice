from contextlib import contextmanager
from email import errors

import allure
import openpyxl
from playwright.sync_api import Page, expect
from pytest_check import check_func, check
from pages.practice_form import PracticeFormPage
from utils.constans.constans import FormLocators
from utils.helpers import read_student_data_from_excel, insert_student_to_db, get_student_from_db_by_email

def test_fill_form_correctly(page: Page, form_page: PracticeFormPage) -> None:
    # 1. Load data via helper
    data = read_student_data_from_excel("C:/Users/Alon/Desktop/Test-DB.xlsx", row=2)

    # 2. Fill form using extracted data
    with allure.soft_step("Fill the form with valid data"):
        form_page.set_first_name(fname=data["fname"])
        form_page.set_last_name(lname=data["lname"])
        form_page.set_email(email=data["email"])
        form_page.set_mobile(phone=data["mobile"])
        form_page.set_gender(gender=data["gender"])

        expect(form_page.email).to_have_value(data["email"])

    with allure.step("Set additional form fields"):
        #form_page.set_year(year=data["year"])
        form_page.set_dob(dob=str(data["db_date_of_birth"]))

        for subject in data["subjects"]:
            form_page.set_subject(subject_name=subject)

        form_page.set_hobbies(hobbies=data["hobbies"])
        form_page.set_picture(file_path=data["picture"])

    with allure.step("Set address and location"):
        form_page.set_current_address(address=data["address"])
        form_page.set_state(state=data["state"])
        form_page.set_city(city=data["city"])

    allure.attach(
        page.screenshot(full_page=True),
        name="filled_form_state",
        attachment_type=allure.attachment_type.PNG,
    )

    form_page.submit_form()

    with allure.step(
        "Verify that the modal title is visible after form submission"
    ):
        expect(form_page.modal_title).to_be_visible()

    # 3. Save to database via helper
    with allure.step("Insert student record into PostgreSQL Database"):
        db_config = {
            "dbname": "postgres",
            "user": "postgres",
            "password": "12345678",
            "host": "localhost",
            "port": "5434",
        }
        insert_student_to_db(student_data=data, db_config=db_config)

    with allure.step("Fetch actual data from PostgreSQL"):
        actual_data = get_student_from_db_by_email(data["email"], db_config)

    with allure.step("Verify database record matches Excel data"):
        # First ensure we actually found a record
        assert actual_data is not None, f"No record found in database for email: {data['email']}"
        
        # Match the DB column names (actual_data) to the parsed Excel dictionary keys (data)
        assert actual_data["first_name"] == data["fname"]
        assert actual_data["last_name"] == data["lname"]
        assert actual_data["email"] == data["email"]
        assert actual_data["gender"] == data["gender_raw"]
        assert actual_data["mobile_number"] == data["mobile"]
        assert actual_data["date_of_birth"] == data["db_date_of_birth"]
        assert actual_data["subjects"] == data["subjects"]
        assert actual_data["hobbies"] == data["hobbies"]
        assert actual_data["picture_file_path"] == data["picture"]
        assert actual_data["current_address"] == data["address"]
        assert actual_data["state"] == data["state"]
        assert actual_data["city"] == data["city"]



def test_fill_form_with_invalid_email(form_page: PracticeFormPage) -> None:
    # form_page = PracticeFormPage(page)
    # form_page.navigate()
    with allure.step("Fill the form with invalid email"):
        form_page.set_first_name(fname="alon")
        form_page.set_last_name(lname="yoffe")
        form_page.set_email(email="alonyoffe1gmail.com")  # Invalid email
        form_page.set_mobile(phone="0548086672")
        form_page.set_gender(gender="male")

    form_page.submit_form()

    expect(form_page.modal_title).to_be_hidden()
