import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager


class TestAutomationTask:
    base_url = "https://automationexercise.com/"

    @pytest.fixture
    def driver(self):
        """Setup and teardown for the WebDriver"""
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service)
        driver.maximize_window()
        yield driver
        driver.quit()

    def test_validate_homepage(self, driver):
        """
        Test to validate the homepage elements and styling.


        This test performs the following validations:
        1. Navigates to the automation exercise.com homepage
        2. Verifies that the 'Home' navigation link is visible
        3. Validates that the 'Home' link has orange color styling
         Expected Results:
        - Home element should be displayed on the page
        - Home element's style attribute should contain 'orange' color
        """
        driver.get(self.base_url+"login")
        email_input_element = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.NAME, "email"))
        )
        email_input_element.send_keys("hagai.tregerman@gmail.com")

        password_input_element = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.NAME, "password"))
        )
        password_input_element.send_keys("KMsuTYNyY@Q5y")

        login_button_element = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH , "//button[text()='Login']"))
        )

        login_button_element.click()

        logged_in_element = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.XPATH, "//a [contains(text(), 'Logged in as')]"))
        )

        assert logged_in_element.is_displayed()
        assert "hagai.tregerman" in logged_in_element.text.lower()

