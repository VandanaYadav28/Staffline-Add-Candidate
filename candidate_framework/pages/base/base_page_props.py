from selenium.webdriver.common.by import By


class BasePageProps:
    def __init__(self, driver):
        self._driver = driver

    @property
    def loading_spinner_loc(self):
        locator = (By.XPATH, "//*[contains(@class, 'loading')]")
        return locator
