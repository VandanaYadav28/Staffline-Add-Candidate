from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class Wait:
    def __init__(self, driver, timeout=60):
        self.driver = driver
        self.timeout = timeout

    def wait_for_element(self, locator, timeout=None):
        """Wait for element to be present"""
        wait_time = timeout if timeout else self.timeout
        return WebDriverWait(self.driver, wait_time).until(
            EC.presence_of_element_located(locator)
        )

    def wait_for_element_to_be_clickable(self, locator, timeout=None):
        """Wait for element to be clickable"""
        wait_time = timeout if timeout else self.timeout
        return WebDriverWait(self.driver, wait_time).until(
            EC.element_to_be_clickable(locator)
        )

    def wait_for_element_to_be_visible(self, locator, timeout=None):
        """Wait for element to be visible"""
        wait_time = timeout if timeout else self.timeout
        return WebDriverWait(self.driver, wait_time).until(
            EC.visibility_of_element_located(locator)
        )

    def until(self, method, timeout=None):
        """Custom wait until condition"""
        wait_time = timeout if timeout else self.timeout
        return WebDriverWait(self.driver, wait_time).until(method)
