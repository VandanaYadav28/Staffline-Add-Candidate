from selenium.webdriver.common.by import By


class LoginPageProps:
    def __init__(self, driver):
        self._driver = driver

    @property
    def username_field_loc(self):
        locator = (By.ID, "txtUserId")
        return locator

    @property
    def password_field_loc(self):
        locator = (By.ID, "txtPassword")
        return locator

    @property
    def login_button_loc(self):
        locator = (By.XPATH, "//button[@type='submit' and text()='Log In']")
        return locator

    @property
    def username_field(self):
        return self._driver.find_element(*self.username_field_loc)

    @property
    def password_field(self):
        return self._driver.find_element(*self.password_field_loc)

    @property
    def login_button(self):
        return self._driver.find_element(*self.login_button_loc)
