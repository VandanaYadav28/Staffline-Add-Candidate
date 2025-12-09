from selenium.webdriver.common.by import By


class AddCandidatePageProps:
    def __init__(self, driver):
        self._driver = driver

    # File Upload
    @property
    def file_input_loc(self):
        locator = (By.CSS_SELECTOR, "input[type='file']")
        return locator

    # Personal Information Fields
    @property
    def first_name_loc(self):
        locator = (By.ID, "txtFirstNameQ")
        return locator

    @property
    def last_name_loc(self):
        locator = (By.ID, "txtLastNameQ")
        return locator

    @property
    def email_loc(self):
        locator = (By.ID, "txtEmailIdQ")
        return locator

    @property
    def phone_loc(self):
        locator = (By.ID, "txtCellNoQ")
        return locator

    @property
    def alternate_phone_loc(self):
        locator = (By.ID, "txtAlternatePhoneNumberQ")
        return locator

    # Location Fields
    @property
    def country_loc(self):
        locator = (By.ID, "ddlCountryQA")
        return locator

    @property
    def state_loc(self):
        locator = (By.ID, "ddlStateQA")
        return locator

    @property
    def city_loc(self):
        locator = (By.ID, "ddlCityQA")
        return locator

    @property
    def postal_code_loc(self):
        locator = (By.ID, "txtPostalCodeQ")
        return locator

    @property
    def address_loc(self):
        locator = (By.ID, "txtAddressQ")
        return locator

    # Work Information
    @property
    def job_search_status_loc(self):
        locator = (By.ID, "ddlJobSearchStatusQ")
        return locator

    @property
    def work_authorization_loc(self):
        locator = (By.ID, "ddlWorkAuthQA")
        return locator

    @property
    def visa_sponsorship_loc(self):
        locator = (By.ID, "ddlNeedVisaSponsorshipQ")
        return locator

    @property
    def willing_to_relocate_loc(self):
        locator = (By.ID, "ddlWillingToRelocateQ")
        return locator

    @property
    def availability_loc(self):
        locator = (By.ID, "ddlAvailabilityQ")
        return locator

    # Skills and Experience
    @property
    def domain_loc(self):
        locator = (By.ID, "ddlProjectTypeQ")
        return locator

    @property
    def sub_domain_loc(self):
        locator = (By.ID, "ddlSubDomainQ")
        return locator

    @property
    def primary_skills_loc(self):
        locator = (By.ID, "ddlPrimarySkillsSet")
        return locator

    @property
    def total_exp_years_loc(self):
        locator = (By.ID, "txtTotalExpYearQ")
        return locator

    @property
    def total_exp_months_loc(self):
        locator = (By.ID, "txtTotalExpMonthQ")
        return locator

    # Candidate Details
    @property
    def source_loc(self):
        locator = (By.ID, "ddlSourceQ")
        return locator

    @property
    def spoke_to_candidate_loc(self):
        locator = (By.ID, "ddlSpoketoCandidateQ")
        return locator

    # Save Button
    @property
    def save_and_exit_button_loc(self):
        locator = (By.XPATH, "//button[contains(text(),'Save and Exit')]")
        return locator

    # Success/Error Messages
    @property
    def success_message_loc(self):
        locator = (By.XPATH, "//*[contains(text(),'Success!') or contains(text(),'saved the candidate profile')]")
        return locator

    @property
    def duplicate_message_loc(self):
        locator = (By.XPATH, "//*[contains(text(), \"You can't move forward\") or contains(text(), 'duplicate')]")
        return locator

    @property
    def validation_error_loc(self):
        locator = (By.XPATH, "//*[contains(text(),'required') or contains(text(),'Required')]")
        return locator

    # Property getters for elements
    @property
    def file_input(self):
        return self._driver.find_element(*self.file_input_loc)

    @property
    def first_name(self):
        return self._driver.find_element(*self.first_name_loc)

    @property
    def last_name(self):
        return self._driver.find_element(*self.last_name_loc)

    @property
    def email(self):
        return self._driver.find_element(*self.email_loc)

    @property
    def phone(self):
        return self._driver.find_element(*self.phone_loc)

    @property
    def country(self):
        return self._driver.find_element(*self.country_loc)

    @property
    def state(self):
        return self._driver.find_element(*self.state_loc)

    @property
    def city(self):
        return self._driver.find_element(*self.city_loc)

    @property
    def save_and_exit_button(self):
        return self._driver.find_element(*self.save_and_exit_button_loc)
