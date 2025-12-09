import time
import os
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pages.base.base_page import BasePage
from pages.add_candidate_page.add_candidate_page_props import AddCandidatePageProps
from utils.ui_utils import take_screenshot, scroll_to_element


class AddCandidatePage(BasePage, AddCandidatePageProps):
    def __init__(self, driver):
        super().__init__(driver)

    def upload_resume(self, resume_path, test_id="TC"):
        """Upload resume file"""
        if not os.path.exists(resume_path):
            raise Exception(f"Resume file not found: {resume_path}")
        
        resume_name = os.path.basename(resume_path)
        print(f"📄 Uploading resume: {resume_name}")
        
        self.file_input.send_keys(resume_path)
        print(f"✅ Resume uploaded successfully")
        
        # Wait for resume to be parsed
        print("⏳ Waiting for resume to be parsed...")
        time.sleep(5)
        take_screenshot(self._driver, test_id, "resume_uploaded")
        
        return resume_name

    def check_for_duplicate(self):
        """Check if duplicate resume message appears"""
        time.sleep(3)
        duplicate_elements = self._driver.find_elements(*self.duplicate_message_loc)
        
        if duplicate_elements:
            print("\n" + "="*70)
            print("✅ DUPLICATE RESUME DETECTED - WORKING AS EXPECTED")
            print("="*70)
            
            for elem in duplicate_elements:
                msg = elem.text.strip()
                if msg:
                    print(f"✅ {msg}")
            
            return True
        
        return False

    def select_country(self, country_value="1"):
        """Select country (default: United States)"""
        print("\n📍 STEP 1: Selecting Country...")
        time.sleep(0.5)
        
        scroll_to_element(self._driver, self.country)
        select_country = Select(self.country)
        
        current_value = self.country.get_attribute("value")
        if not current_value or current_value in ["", "0", "-1"]:
            select_country.select_by_value(country_value)
            print(f"✅ Country: United States (selected)")
            time.sleep(2)  # Wait for State dropdown to populate
        else:
            print(f"✅ Country: Already selected")

    def select_state_first_option(self):
        """Select first available state from dropdown"""
        print("\n📍 STEP 2: Selecting State (first value)...")
        time.sleep(2)  # Wait for State options to load
        
        scroll_to_element(self._driver, self.state)
        select_state = Select(self.state)
        
        if len(select_state.options) > 1:
            first_option = select_state.options[1]
            first_text = first_option.text
            
            select_state.select_by_index(1)
            time.sleep(1)
            
            print(f"✅ State: {first_text} (first value selected)")
        else:
            print(f"⚠ State dropdown only has {len(select_state.options)} option(s)")
        
        # Wait for City dropdown to populate
        print("⏳ Waiting for City dropdown to populate...")
        time.sleep(4)

    def select_city_with_retry(self, max_retries=5):
        """Select first available city with multiple retry attempts"""
        print("\n📍 STEP 3: Selecting City...")
        
        city_selected = False
        
        for attempt in range(1, max_retries + 1):
            try:
                print(f"🔄 City selection attempt {attempt}/{max_retries}...")
                
                scroll_to_element(self._driver, self.city)
                
                # Click dropdown to activate
                try:
                    self.city.click()
                    time.sleep(0.5)
                except:
                    pass
                
                select_city = Select(self.city)
                options = select_city.options
                
                print(f"   ℹ City dropdown has {len(options)} option(s)")
                
                if len(options) > 1:
                    for idx, option in enumerate(options):
                        if idx == 0:
                            continue
                        
                        opt_val = option.get_attribute("value")
                        opt_text = option.text.strip()
                        
                        if opt_val and opt_val not in ["", "0", "-1", "Select"] and opt_text:
                            # Try multiple selection methods
                            try:
                                select_city.select_by_value(opt_val)
                                time.sleep(1)
                            except:
                                try:
                                    select_city.select_by_index(idx)
                                    time.sleep(1)
                                except:
                                    # JavaScript fallback
                                    self._driver.execute_script(f"""
                                        var select = arguments[0];
                                        select.value = '{opt_val}';
                                        select.dispatchEvent(new Event('change', {{ bubbles: true }}));
                                    """, self.city)
                                    time.sleep(1.5)
                            
                            # Verify selection
                            selected_value = self.city.get_attribute("value")
                            if selected_value and selected_value not in ["", "0", "-1"]:
                                print(f"✅ City: {opt_text} (selected)")
                                city_selected = True
                                break
                    
                    if city_selected:
                        break
                
                if not city_selected and attempt < max_retries:
                    time.sleep(2)
                    
            except Exception as e:
                print(f"⚠ Attempt {attempt} error: {str(e)[:50]}")
                if attempt < max_retries:
                    time.sleep(2)
        
        if not city_selected:
            print(f"❌ CRITICAL: Failed to select City after {max_retries} attempts!")
            
            # Final fallback with JavaScript
            try:
                result = self._driver.execute_script("""
                    var select = document.getElementById('ddlCityQA');
                    var options = select.options;
                    for (var i = 1; i < options.length; i++) {
                        var val = options[i].value;
                        if (val && val != '' && val != '0' && val != '-1') {
                            select.selectedIndex = i;
                            select.value = val;
                            select.dispatchEvent(new Event('change', { bubbles: true }));
                            return { value: val, text: options[i].text };
                        }
                    }
                    return null;
                """)
                
                if result:
                    time.sleep(2)
                    verify = self.city.get_attribute("value")
                    if verify and verify not in ["", "0", "-1"]:
                        print(f"✅ FALLBACK SUCCESS: City forced to: {result['text']}")
                        city_selected = True
            except Exception as fallback_error:
                print(f"❌ Fallback failed: {str(fallback_error)[:60]}")
        
        return city_selected

    def fill_mandatory_fields(self, test_id="TC"):
        """Fill all mandatory fields"""
        print("\n📝 Filling mandatory fields...")
        
        # Location fields already filled by separate methods
        take_screenshot(self._driver, test_id, "location_fields")
        
        # Source - Staffline
        try:
            source = self._driver.find_element(*self.source_loc)
            scroll_to_element(self._driver, source)
            staffline_option = self._driver.find_element(By.XPATH, "//select[@id='ddlSourceQ']/option[contains(text(),'Staffline')]")
            self._driver.execute_script("arguments[0].selected = true; arguments[0].dispatchEvent(new Event('change'));", staffline_option)
            print("✅ Source: Staffline")
        except Exception as e:
            print(f"⚠ Source: {str(e)[:80]}")
        
        # Domain/Project Type - IT
        try:
            domain = self._driver.find_element(*self.domain_loc)
            scroll_to_element(self._driver, domain)
            select_domain = Select(domain)
            select_domain.select_by_visible_text("IT")
            print("✅ Domain: IT")
            time.sleep(2)
        except Exception as e:
            print(f"⚠ Domain: {str(e)[:80]}")
        
        # More fields can be added here...
        
        take_screenshot(self._driver, test_id, "mandatory_fields_filled")

    def click_save_and_exit(self):
        """Click Save and Exit button"""
        print("\n💾 Clicking Save and Exit button...")
        time.sleep(2)
        
        scroll_to_element(self._driver, self.save_and_exit_button)
        self.save_and_exit_button.click()
        print("✅ Clicked Save and Exit")
        time.sleep(5)

    def check_for_success_message(self):
        """Check if success message appears"""
        success_elements = self._driver.find_elements(*self.success_message_loc)
        
        if success_elements:
            for elem in success_elements:
                elem_text = elem.text.strip()
                if elem_text and len(elem_text) > 10:
                    print(f"\n✅ Success Message: {elem_text}")
                    return True
        
        return False

    def check_for_validation_errors(self):
        """Check if validation errors appear"""
        error_elements = self._driver.find_elements(*self.validation_error_loc)
        
        if error_elements:
            errors = []
            for elem in error_elements:
                elem_text = elem.text.strip()
                if elem_text and "required" in elem_text.lower():
                    errors.append(elem_text)
                    print(f"❌ Validation Error: {elem_text}")
            return errors
        
        return []
