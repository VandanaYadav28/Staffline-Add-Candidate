from selenium.webdriver.common.by import By
from pages.base.base_page_props import BasePageProps
from utils.wait import Wait


class BasePage(BasePageProps):
    def __init__(self, driver):
        super().__init__(driver)
        self._driver = driver
        self.wait = Wait(self._driver)

    def refresh_window(self):
        """Refresh the current page"""
        self._driver.refresh()

    def scroll_to_page_bottom(self):
        """Scroll to bottom of page"""
        self._driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")

    def move_to_specific_element(self, element):
        """Scroll to specific element"""
        self._driver.execute_script('arguments[0].scrollIntoView({block: "center", inline: "center"})', element)

    def validate_element_is_not_present(self, locator):
        """Check if element is not present"""
        return len(self._driver.find_elements(*locator)) == 0

    def validate_element_is_present(self, locator):
        """Check if element is present"""
        return len(self._driver.find_elements(*locator)) > 0

    def wait_for_loading_to_complete(self):
        """Wait for loading spinner to disappear"""
        self.wait.until(lambda x: not len(self._driver.find_elements(*self.loading_spinner_loc)))

    def get_element_count(self, locator):
        """Get count of elements"""
        return len(self._driver.find_elements(*locator))
