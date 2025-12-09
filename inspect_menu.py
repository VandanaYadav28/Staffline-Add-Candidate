"""
Script to inspect the menu structure after login
"""
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time

LOGIN_URL = "https://staffline-qa.compunnel.com/Login/Login"
USERNAME = "2184"
PASSWORD = "Abcd@1234"

service = Service(ChromeDriverManager().install())
chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("prefs", {
    "credentials_enable_service": False,
    "profile.password_manager_enabled": False,
})

driver = webdriver.Chrome(service=service, options=chrome_options)
driver.maximize_window()
wait = WebDriverWait(driver, 20)

try:
    # Login
    driver.get(LOGIN_URL)
    time.sleep(3)
    
    username_field = wait.until(EC.element_to_be_clickable((By.ID, "txtUserId")))
    password_field = wait.until(EC.element_to_be_clickable((By.ID, "txtPassword")))
    
    username_field.send_keys(USERNAME)
    password_field.send_keys(PASSWORD)
    
    login_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@type='submit' and text()='Log In']")))
    login_button.click()
    
    time.sleep(5)
    print("✅ Login completed\n")
    
    # Inspect menu structure
    print("="*70)
    print("INSPECTING LEFT MENU STRUCTURE")
    print("="*70)
    
    # Find all links
    all_links = driver.find_elements(By.TAG_NAME, "a")
    print(f"\nTotal links found: {len(all_links)}\n")
    
    menu_items = []
    for idx, link in enumerate(all_links, 1):
        text = link.text.strip()
        href = link.get_attribute("href")
        classes = link.get_attribute("class")
        
        # Filter likely menu items
        if text and len(text) < 50:  # Menu items usually have short text
            menu_items.append({
                'index': idx,
                'text': text,
                'href': href,
                'class': classes
            })
    
    print(f"Potential Menu Items ({len(menu_items)}):")
    print("-"*70)
    for item in menu_items[:30]:  # Show first 30 items
        print(f"{item['index']:3d}. Text: '{item['text']}'")
        if item['href']:
            print(f"     URL: {item['href']}")
        print()
    
    # Look specifically for navigation/menu elements
    print("\n" + "="*70)
    print("SEARCHING FOR NAVIGATION ELEMENTS")
    print("="*70)
    
    nav_elements = driver.find_elements(By.TAG_NAME, "nav")
    print(f"\n<nav> elements found: {len(nav_elements)}")
    
    ul_elements = driver.find_elements(By.TAG_NAME, "ul")
    print(f"<ul> elements found: {len(ul_elements)}")
    
    # Look for specific menu items
    print("\n" + "="*70)
    print("SEARCHING FOR SPECIFIC MENU ITEMS")
    print("="*70)
    
    search_terms = ["Staffing", "Candidates", "Add", "Candidate", "My Organizer"]
    for term in search_terms:
        elements = driver.find_elements(By.XPATH, f"//*[contains(text(), '{term}')]")
        print(f"\nElements containing '{term}': {len(elements)}")
        for idx, elem in enumerate(elements[:5], 1):
            print(f"  {idx}. Tag: {elem.tag_name}, Text: '{elem.text[:50]}'")
    
    print("\n" + "="*70)
    print("Current URL:", driver.current_url)
    print("="*70)
    
    print("\n⏱ Browser will stay open for 60 seconds for manual inspection...")
    time.sleep(60)
    
except Exception as e:
    print(f"Error: {str(e)}")
    print("\n⏱ Browser will stay open for 60 seconds...")
    time.sleep(60)
finally:
    driver.quit()
    print("\n✅ Browser closed")
