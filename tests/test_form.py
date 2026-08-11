from contextlib import contextmanager
from email import errors

import allure
import openpyxl
from playwright.sync_api import Page, expect
from pytest_check import check_func, check
from pages.practice_form import PracticeFormPage
from utils.constans.constans import FormLocators

def test_fill_form_correctly(page: Page, form_page: PracticeFormPage) -> None:
    wb = openpyxl.load_workbook("C:/Users/Alon/Desktop/Test-DB.xlsx")
    sheet = wb.active

    # Read basic strings (assuming row 1 has headers, data is on row 2)
    fname = sheet.cell(row=2, column=1).value
    lname = sheet.cell(row=2, column=2).value
    email = sheet.cell(row=2, column=3).value
    gender = sheet.cell(row=2, column=4).value.lower()  # Convert "Male" to "male"

    # Excel often drops leading zeros on numbers, so we cast to string and fix if needed
    mobile = str(sheet.cell(row=2, column=5).value)
    if len(mobile) == 9 and not mobile.startswith("0"):
        mobile = f"0{mobile}"

    # Extract just the year "2026" from "11 Aug 2026" for your POM method
    dob_raw = str(sheet.cell(row=2, column=6).value)
    year = dob_raw.split(" ")[-1]

    # Convert "Maths, English" into a list: ["Maths", "English"]
    subjects_raw = sheet.cell(row=2, column=7).value
    subjects = [s.strip() for s in subjects_raw.split(",")]

    # Convert "Sports, Music" into a lowercase list: ["sports", "music"]
    hobbies_raw = sheet.cell(row=2, column=8).value
    hobbies = [h.strip().lower() for h in hobbies_raw.split(",")]

    picture = sheet.cell(row=2, column=9).value
    address = sheet.cell(row=2, column=10).value
    state = sheet.cell(row=2, column=11).value
    city = sheet.cell(row=2, column=12).value

    wb.close() # Good practice to close the file

    with allure.soft_step("Fill the form with valid data"):
        form_page.set_first_name(fname=fname)
        form_page.set_last_name(lname=lname)
        form_page.set_email(email=email)
        form_page.set_mobile(phone=mobile)
        form_page.set_gender(gender=gender)
        #expect(form_page.email).to_have_value("alonyoffe1@gmail.com")

                
    with allure.step("Set additional form fields"):
        form_page.set_dob(dob=dob_raw)
        form_page.set_year(year=year)

        for subject in subjects:
            form_page.set_subject(subject_name=subject)
            
        form_page.set_hobbies(hobbies=hobbies)
        form_page.set_picture(file_path=FormLocators.FILE_PATH)

    with allure.step("Set address and location"):
        form_page.set_current_address(address=address)
        form_page.set_state(state=state)
        form_page.set_city(city=city)

    allure.attach(
        page.screenshot(full_page=True),
        name="filled_form_state",
        attachment_type=allure.attachment_type.PNG
    )

    form_page.submit_form()

    with allure.step("Verify that the modal title is visible after form submission"):
        expect(form_page.modal_title).to_be_visible()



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
