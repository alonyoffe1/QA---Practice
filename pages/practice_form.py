from playwright.sync_api import Page
from utils.constans.constans import FormLocators


class PracticeFormPage:

    FIRST_NAME_ID = "firstName"
    LAST_NAME_ID = "lastName"
    EMAIL_ID = "userEmail"
    GENDER_MALE_ID = "gender-radio-1"
    GENDER_FEMALE_ID = "gender-radio-2"
    GENDER_OTHER_ID = "gender-radio-3"
    MOBILE_ID = "userNumber"
    DATE_OF_BIRTH_ID = "dateOfBirthInput"
    YEAR_DROPDOWN_CLASS = ".react-datepicker__year-select"
    SUBJECT_CONTAINER_CSS = ".subjects-auto-complete__input-container.css-19bb58m"
    SUBJECTS_INPUT_ID = "subjectsInput"
    HOBBIES_SPORTS_ID = "hobbies-checkbox-1"
    HOBBIES_READING_ID = "hobbies-checkbox-2"
    HOBBIES_MUSIC_ID = "hobbies-checkbox-3"
    UPLOAD_PICTURE_ID = "uploadPicture"
    CURRENT_ADDRESS_ID = "currentAddress"
    STATE_ID = "react-select-3-input"
    CITY_ID = "react-select-4-input"
    SUBMIT_BUTTON_ID = "submit"
    MODAL_TITLE_ID = "example-modal-sizes-title-lg"

    def __init__(self, page: Page):

        self.page = page
        self.url = FormLocators.URL

        # --- Locators ---
        self.first_name = page.locator(f"#{self.FIRST_NAME_ID}")
        self.last_name = page.locator(f"#{self.LAST_NAME_ID}")
        self.email = page.locator(f"#{self.EMAIL_ID}")
        self.gender_male = page.locator(f"#{self.GENDER_MALE_ID}")
        self.mobile = page.locator(f"#{self.MOBILE_ID}")

        self.dob_input = page.locator(f"#{self.DATE_OF_BIRTH_ID}")
        self.year_dropdown = page.locator(f"{self.YEAR_DROPDOWN_CLASS}")

        self.subjects_input_container = page.locator(
            f"{self.SUBJECT_CONTAINER_CSS}"
        )
        self.subjects_input = page.locator(f"#{self.SUBJECTS_INPUT_ID}")

        self.sports_checkbox = page.locator(f"#{self.HOBBIES_SPORTS_ID}")
        self.reading_checkbox = page.locator(f"#{self.HOBBIES_READING_ID}")
        self.music_checkbox = page.locator(f"#{self.HOBBIES_MUSIC_ID}")
        self.upload_picture = page.locator(f"#{self.UPLOAD_PICTURE_ID}")

        self.current_address = page.locator(f"#{self.CURRENT_ADDRESS_ID}")
        self.state_dropdown = page.locator(f"#{self.STATE_ID}")
        self.city_dropdown = page.locator(f"#{self.CITY_ID}")

        self.submit_btn = page.locator(f"#{self.SUBMIT_BUTTON_ID}")
        self.modal_title = page.locator(f"#{self.MODAL_TITLE_ID}")


    def fill_personal_details(self, fname: str, lname: str, email: str, phone: str):
        # ב-Playwright אין חובה לעשות click לפני fill, הפונקציה fill עושה זאת אוטומטית
        self.first_name.fill(fname)
        self.last_name.fill(lname)
        self.email.fill(email)
        self.gender_male.check()
        self.mobile.fill(phone)

    def set_first_name(self, fname: str):
        self.first_name.fill(fname)

    def set_last_name(self, lname: str):
        self.last_name.fill(lname)

    def set_email(self, email: str):
        self.email.fill(email)

    def set_mobile(self, phone: str):
        self.mobile.fill(phone)

    def set_gender(self, gender: str):
        if gender == "male":
            self.gender_male.check()
        elif gender == "female":
            self.gender_female.check()
        elif gender == "other":
            self.gender_other.check()

    def set_date_of_birth(self, year: str):
        self.dob_input.click()
        self.year_dropdown.select_option(year)
        self.page.get_by_role("gridcell", name="Choose Friday, August 5th,").click()

    def set_dob(self, dob: str):
        self.dob_input.fill(dob)

    def set_year(self, year: str):
        self.year_dropdown.select_option('1999')  # Example: Select year 1999, you can modify this as needed

    def set_subject(self, subject_name: str):
        self.subjects_input_container.click()
        self.subjects_input.fill(subject_name)
        self.subjects_input.press("Tab")

    def set_hobbies(self, hobbies: list):
        for hobby in hobbies:
            if hobby == "sports":
                self.sports_checkbox.check()
            elif hobby == "reading":
                self.reading_checkbox.check()
            elif hobby == "music":
                self.music_checkbox.check()

    def set_picture(self, file_path: str):
        self.upload_picture.set_input_files(file_path)

    def set_current_address(self, address: str):
        self.current_address.fill(address)

    def set_state(self, state: str):
        self.state_dropdown.fill(state)
        self.state_dropdown.press("Enter")

    def set_city(self, city: str):
        self.city_dropdown.fill(city)
        self.city_dropdown.press("Enter")

    def submit_form(self):
        self.submit_btn.click()
