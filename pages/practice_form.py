from playwright.sync_api import Page
from utils.constans.constans import FormLocators


class PracticeFormPage:

    def __init__(self, page: Page):

        self.page = page
        self.url = FormLocators.URL

        # --- Locators ---
        self.first_name = page.locator(f"#{FormLocators.FIRST_NAME_ID}")
        self.last_name = page.locator(f"#{FormLocators.LAST_NAME_ID}")
        self.email = page.locator(f"#{FormLocators.EMAIL_ID}")
        self.gender_male = page.locator(f"#{FormLocators.GENDER_MALE_ID}")
        self.mobile = page.locator(f"#{FormLocators.MOBILE_ID}")

        self.dob_input = page.locator(f"#{FormLocators.DATE_OF_BIRTH_ID}")
        self.year_dropdown = page.locator(f"{FormLocators.YEAR_DROPDOWN_CLASS}")

        self.subjects_input_container = page.locator(
            f"{FormLocators.SUBJECT_CONTAINER_CSS}"
        )
        self.subjects_input = page.locator(f"#{FormLocators.SUBJECTS_INPUT_ID}")

        self.sports_checkbox = page.locator(f"#{FormLocators.HOBBIES_SPORTS_ID}")
        self.reading_checkbox = page.locator(f"#{FormLocators.HOBBIES_READING_ID}")
        self.music_checkbox = page.locator(f"#{FormLocators.HOBBIES_MUSIC_ID}")
        self.upload_picture = page.locator(f"#{FormLocators.UPLOAD_PICTURE_ID}")

        self.current_address = page.locator(f"#{FormLocators.CURRENT_ADDRESS_ID}")
        self.state_dropdown = page.locator(f"#{FormLocators.STATE_ID}")
        self.city_dropdown = page.locator(f"#{FormLocators.CITY_ID}")

        self.submit_btn = page.locator(f"#{FormLocators.SUBMIT_BUTTON_ID}")
        self.modal_title = page.locator(f"#{FormLocators.MODAL_TITLE_ID}")

    # --- Actions ---
    def navigate(self):
        self.page.goto(self.url)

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

    def set_subject(self, subject_name: str):
        self.subjects_input_container.click()
        self.subjects_input.fill(subject_name)
        self.subjects_input.press("Enter")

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
