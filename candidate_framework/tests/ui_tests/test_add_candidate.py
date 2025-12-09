from tests.base_ui_test import BaseUITest
from utils.config_loader import config
from utils.ui_utils import take_screenshot


class TestAddCandidate(BaseUITest):

    def test_duplicate_resume_detection(self, setup_and_tear_down):
        """Test Case 1: Verify duplicate resume detection with existing resume"""
        self.driver = setup_and_tear_down
        
        # Step 1: Login
        print("\n" + "="*70)
        print("TEST CASE 1: Duplicate Resume Detection")
        print("="*70)
        
        self.log_in_as_saved_user()
        
        # Step 2: Navigate to Add Candidate
        add_candidate_page = self.navigate_to_add_candidate()
        take_screenshot(self.driver, "TC001", "01_add_candidate_page")
        
        # Step 3: Upload existing resume
        existing_resume = config['resumes']['existing_resume_path']
        resume_name = add_candidate_page.upload_resume(existing_resume, "TC001")
        
        # Step 4: Check for duplicate detection
        is_duplicate = add_candidate_page.check_for_duplicate()
        
        # Assertion: Duplicate should be detected
        assert is_duplicate, "Duplicate resume was not detected"
        
        take_screenshot(self.driver, "TC001", "02_duplicate_detected")
        print("\n✅ TEST PASSED: Duplicate resume detected successfully")

    def test_add_new_candidate(self, setup_and_tear_down):
        """Test Case 2: Add new candidate with new resume"""
        self.driver = setup_and_tear_down
        
        # Step 1: Login
        print("\n" + "="*70)
        print("TEST CASE 2: Add New Candidate")
        print("="*70)
        
        self.log_in_as_saved_user()
        
        # Step 2: Navigate to Add Candidate (via duplicate flow if needed)
        # For now, directly navigate
        add_candidate_page = self.navigate_to_add_candidate()
        take_screenshot(self.driver, "TC002", "01_add_candidate_page")
        
        # Step 3: Upload new resume
        new_resume = config['resumes']['new_resume_path']
        resume_name = add_candidate_page.upload_resume(new_resume, "TC002")
        
        # Step 4: Check for duplicate (should not be duplicate)
        is_duplicate = add_candidate_page.check_for_duplicate()
        
        if is_duplicate:
            print("⚠ Duplicate detected for new resume, proceeding anyway...")
        
        # Step 5: Fill location fields with proper cascade
        add_candidate_page.select_country()
        add_candidate_page.select_state_first_option()
        city_selected = add_candidate_page.select_city_with_retry()
        
        # Assertion: City must be selected
        assert city_selected, "City field was not selected - cannot proceed"
        
        # Step 6: Fill other mandatory fields
        add_candidate_page.fill_mandatory_fields("TC002")
        
        # Step 7: Click Save and Exit
        add_candidate_page.click_save_and_exit()
        
        # Step 8: Check for success message
        success = add_candidate_page.check_for_success_message()
        
        if success:
            print("\n✅ TEST PASSED: Candidate added successfully")
            take_screenshot(self.driver, "TC002", "03_success")
        else:
            # Check for validation errors
            errors = add_candidate_page.check_for_validation_errors()
            take_screenshot(self.driver, "TC002", "03_validation_errors")
            
            if errors:
                assert False, f"Validation errors found: {errors}"
            else:
                assert False, "No success message or validation errors found"
