"""
Helper script to inspect the ATS login page and find element IDs
This will help us identify the correct selectors for automation
"""

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time

def inspect_login_page():
    """Open the login page and print all form elements"""
    
    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")
    
    driver = webdriver.Chrome(options=chrome_options)
    
    try:
        print("Opening ATS portal login page...")
        driver.get("https://staffline-qa.compunnel.com/")
        time.sleep(3)  # Wait for page to load
        
        print("\n" + "="*60)
        print("INSPECTING LOGIN PAGE ELEMENTS")
        print("="*60 + "\n")
        
        # Find all input fields
        print("📝 INPUT FIELDS:")
        print("-" * 60)
        inputs = driver.find_elements(By.TAG_NAME, "input")
        for i, inp in enumerate(inputs, 1):
            input_type = inp.get_attribute("type")
            input_id = inp.get_attribute("id")
            input_name = inp.get_attribute("name")
            input_class = inp.get_attribute("class")
            input_placeholder = inp.get_attribute("placeholder")
            
            print(f"\nInput {i}:")
            print(f"  Type: {input_type}")
            print(f"  ID: {input_id}")
            print(f"  Name: {input_name}")
            print(f"  Class: {input_class}")
            print(f"  Placeholder: {input_placeholder}")
        
        # Find all buttons
        print("\n" + "="*60)
        print("🔘 BUTTONS:")
        print("-" * 60)
        buttons = driver.find_elements(By.TAG_NAME, "button")
        for i, btn in enumerate(buttons, 1):
            btn_id = btn.get_attribute("id")
            btn_name = btn.get_attribute("name")
            btn_class = btn.get_attribute("class")
            btn_text = btn.text
            btn_type = btn.get_attribute("type")
            
            print(f"\nButton {i}:")
            print(f"  ID: {btn_id}")
            print(f"  Name: {btn_name}")
            print(f"  Class: {btn_class}")
            print(f"  Text: {btn_text}")
            print(f"  Type: {btn_type}")
        
        # Also check for input type="submit"
        submit_inputs = driver.find_elements(By.CSS_SELECTOR, "input[type='submit']")
        if submit_inputs:
            print("\n" + "-" * 60)
            print("SUBMIT INPUTS:")
            for i, inp in enumerate(submit_inputs, 1):
                print(f"\nSubmit Input {i}:")
                print(f"  ID: {inp.get_attribute('id')}")
                print(f"  Name: {inp.get_attribute('name')}")
                print(f"  Value: {inp.get_attribute('value')}")
                print(f"  Class: {inp.get_attribute('class')}")
        
        print("\n" + "="*60)
        print("✓ Inspection complete!")
        print("="*60 + "\n")
        
        print("💡 TIP: Look for:")
        print("  - Username field: Usually has type='text' or type='email'")
        print("  - Password field: Has type='password'")
        print("  - Login button: Check ID, Name, or Text to identify it")
        
        print("\nBrowser will stay open for 30 seconds for manual inspection...")
        print("Press Ctrl+C in terminal to close earlier.\n")
        time.sleep(30)
        
    except KeyboardInterrupt:
        print("\n✓ Closing browser...")
    except Exception as e:
        print(f"\n✗ Error: {str(e)}")
    finally:
        driver.quit()
        print("✓ Browser closed")

if __name__ == "__main__":
    inspect_login_page()
