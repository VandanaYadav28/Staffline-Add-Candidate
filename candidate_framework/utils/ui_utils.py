import os
import time
from datetime import datetime


def take_screenshot(driver, test_id, step_name, screenshot_dir="test_reports/screenshots"):
    """Take screenshot and save with test ID and step name"""
    if not os.path.exists(screenshot_dir):
        os.makedirs(screenshot_dir)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{test_id}_{step_name}_{timestamp}.png"
    filepath = os.path.join(screenshot_dir, filename)
    
    driver.save_screenshot(filepath)
    print(f"📸 Screenshot saved: {filename}")
    return filepath


def scroll_to_element(driver, element):
    """Scroll element into view"""
    driver.execute_script("arguments[0].scrollIntoView({block: 'center', inline: 'center'});", element)
    time.sleep(0.5)


def get_element_count(driver, locator):
    """Get count of elements matching locator"""
    return len(driver.find_elements(*locator))
