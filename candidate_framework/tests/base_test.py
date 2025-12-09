class BaseTest:
    """Base test class with common test utilities"""
    
    def get_count_of_elements_on_screen(self, locator):
        """Get count of elements on screen"""
        return len(self.driver.find_elements(*locator))
    
    def assert_element_present(self, locator, message=""):
        """Assert element is present"""
        count = self.get_count_of_elements_on_screen(locator)
        assert count > 0, message or f"Element not found: {locator}"
    
    def assert_element_not_present(self, locator, message=""):
        """Assert element is not present"""
        count = self.get_count_of_elements_on_screen(locator)
        assert count == 0, message or f"Element should not be present: {locator}"
