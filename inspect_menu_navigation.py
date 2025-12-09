from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
import time

# Setup Chrome options
chrome_options = Options()
chrome_options.add_argument("--start-maximized")
chrome_options.add_experimental_option("prefs", {
    "credentials_enable_service": False,
    "profile.password_manager_enabled": False
})

driver = webdriver.Chrome(options=chrome_options)
wait = WebDriverWait(driver, 20)

try:
    print("\n" + "="*70)
    print("INSPECTING MENU NAVIGATION ELEMENTS")
    print("="*70 + "\n")
    
    # Login
    print("📍 Logging in...")
    driver.get("https://staffline-qa.compunnel.com/Home/Login")
    time.sleep(5)
    
    try:
        userid = wait.until(EC.presence_of_element_located((By.ID, "txtUserId")))
        userid.send_keys("2184")
        driver.find_element(By.ID, "txtPassword").send_keys("Abcd@1234")
        driver.find_element(By.ID, "signInButton").click()
    except:
        print("⚠ Login page elements not found, might already be logged in")
    
    # Wait for dashboard
    time.sleep(10)
    
    # Handle Microsoft SSO if present
    if "microsoftonline.com" in driver.current_url or "login.live.com" in driver.current_url:
        print("⚠ Microsoft SSO detected, waiting...")
        time.sleep(5)
    print("✅ Logged in successfully\n")
    print(f"Current URL: {driver.current_url}\n")
    
    # Inspect hamburger/menu toggle
    print("="*70)
    print("HAMBURGER / MENU TOGGLE")
    print("="*70)
    
    menu_toggle_selectors = [
        "//i[contains(@class, 'fa-bars')]",
        "//button[contains(@class, 'sidebar-toggle')]",
        "//a[contains(@class, 'sidebar-toggle')]",
        "//*[@class='hamburger']",
        "//*[contains(@class, 'menu-toggle')]",
        "//*[contains(@class, 'navbar-toggle')]"
    ]
    
    for selector in menu_toggle_selectors:
        try:
            elements = driver.find_elements(By.XPATH, selector)
            if elements:
                for idx, elem in enumerate(elements):
                    try:
                        print(f"\n✅ Found with: {selector}")
                        print(f"   Element {idx}: tag='{elem.tag_name}'")
                        print(f"   ID: '{elem.get_attribute('id')}'")
                        print(f"   Class: '{elem.get_attribute('class')}'")
                        print(f"   Text: '{elem.text}'")
                        print(f"   Displayed: {elem.is_displayed()}")
                    except:
                        pass
        except:
            pass
    
    # Inspect sidebar/navigation menu
    print("\n" + "="*70)
    print("SIDEBAR / NAVIGATION MENU")
    print("="*70)
    
    # Look for sidebar container
    sidebar_selectors = [
        "//*[contains(@class, 'sidebar')]",
        "//*[contains(@class, 'navigation')]",
        "//*[contains(@class, 'left-panel')]",
        "//*[contains(@class, 'menu')]"
    ]
    
    for selector in sidebar_selectors:
        try:
            elements = driver.find_elements(By.XPATH, selector)
            if elements:
                print(f"\n✅ Found sidebar with: {selector}")
                print(f"   Total elements: {len(elements)}")
                for idx, elem in enumerate(elements[:2]):  # Show first 2
                    try:
                        print(f"\n   Element {idx}:")
                        print(f"      ID: '{elem.get_attribute('id')}'")
                        print(f"      Class: '{elem.get_attribute('class')}'")
                        print(f"      Displayed: {elem.is_displayed()}")
                    except:
                        pass
        except:
            pass
    
    # Look for Staffing menu
    print("\n" + "="*70)
    print("STAFFING MENU")
    print("="*70)
    
    staffing_selectors = [
        "//a[contains(text(), 'Staffing')]",
        "//span[contains(text(), 'Staffing')]",
        "//li[contains(text(), 'Staffing')]",
        "//*[contains(@class, 'menu') and contains(., 'Staffing')]"
    ]
    
    for selector in staffing_selectors:
        try:
            elements = driver.find_elements(By.XPATH, selector)
            if elements:
                for idx, elem in enumerate(elements):
                    try:
                        print(f"\n✅ Found with: {selector}")
                        print(f"   Element {idx}: tag='{elem.tag_name}'")
                        print(f"   ID: '{elem.get_attribute('id')}'")
                        print(f"   Class: '{elem.get_attribute('class')}'")
                        print(f"   Text: '{elem.text[:50]}'")
                        print(f"   Href: '{elem.get_attribute('href')}'")
                        print(f"   Displayed: {elem.is_displayed()}")
                    except:
                        pass
        except:
            pass
    
    # Look for Candidates menu
    print("\n" + "="*70)
    print("CANDIDATES MENU")
    print("="*70)
    
    candidates_selectors = [
        "//a[contains(text(), 'Candidates')]",
        "//span[contains(text(), 'Candidates')]",
        "//li[contains(text(), 'Candidates')]",
        "//*[contains(@class, 'menu') and contains(., 'Candidates')]"
    ]
    
    for selector in candidates_selectors:
        try:
            elements = driver.find_elements(By.XPATH, selector)
            if elements:
                for idx, elem in enumerate(elements):
                    try:
                        print(f"\n✅ Found with: {selector}")
                        print(f"   Element {idx}: tag='{elem.tag_name}'")
                        print(f"   ID: '{elem.get_attribute('id')}'")
                        print(f"   Class: '{elem.get_attribute('class')}'")
                        print(f"   Text: '{elem.text[:50]}'")
                        print(f"   Href: '{elem.get_attribute('href')}'")
                        print(f"   Displayed: {elem.is_displayed()}")
                    except:
                        pass
        except:
            pass
    
    # Look for Add New Candidate link
    print("\n" + "="*70)
    print("ADD NEW CANDIDATE LINK")
    print("="*70)
    
    add_candidate_selectors = [
        "//a[contains(text(), 'Add New Candidate')]",
        "//a[contains(text(), 'Add Candidate')]",
        "//a[@href='/AddEditCandidate/Index']",
        "//a[contains(@href, 'AddEditCandidate')]",
        "//*[contains(text(), 'Add New Candidate')]"
    ]
    
    for selector in add_candidate_selectors:
        try:
            elements = driver.find_elements(By.XPATH, selector)
            if elements:
                for idx, elem in enumerate(elements):
                    try:
                        print(f"\n✅ Found with: {selector}")
                        print(f"   Element {idx}: tag='{elem.tag_name}'")
                        print(f"   ID: '{elem.get_attribute('id')}'")
                        print(f"   Class: '{elem.get_attribute('class')}'")
                        print(f"   Text: '{elem.text}'")
                        print(f"   Href: '{elem.get_attribute('href')}'")
                        print(f"   Displayed: {elem.is_displayed()}")
                    except:
                        pass
        except:
            pass
    
    # List all links on the page
    print("\n" + "="*70)
    print("ALL NAVIGATION LINKS (containing 'Candidate' or 'Staffing')")
    print("="*70)
    
    all_links = driver.find_elements(By.TAG_NAME, "a")
    for idx, link in enumerate(all_links):
        try:
            href = link.get_attribute("href")
            text = link.text.strip()
            if (href and ("Candidate" in href or "Staffing" in href)) or (text and ("Candidate" in text or "Staffing" in text)):
                print(f"\n{idx}. {text[:50]}")
                print(f"   Href: {href}")
                print(f"   Class: {link.get_attribute('class')}")
                print(f"   Displayed: {link.is_displayed()}")
        except:
            pass
    
    print("\n" + "="*70)
    print("Press Ctrl+C to exit (keeping browser open for 120 seconds)...")
    print("="*70)
    time.sleep(120)
    
except KeyboardInterrupt:
    print("\n\n✅ Inspection completed")
except Exception as e:
    print(f"\n❌ Error: {str(e)}")
    import traceback
    traceback.print_exc()
finally:
    driver.quit()
