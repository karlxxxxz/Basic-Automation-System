from selenium import webdriver
import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select


def validate_inputs(driver):
    try:
        driver.find_element(By.ID, "fullName").clear()
        driver.find_element(By.ID, "fullName").send_keys("Karl Kent T. Amarila")
        time.sleep(0.6)

        # email
        driver.find_element(By.ID, "email").clear()
        driver.find_element(By.ID, "email").send_keys("amarilakarl@example.com")
        time.sleep(0.5)

        # position
        Select(driver.find_element(By.ID, "position")).select_by_visible_text("Lawyer")
        time.sleep(0.5)

        # experience
        exp = driver.find_element(By.ID, "experience")
        exp.clear()
        exp.send_keys("2")
        time.sleep(0.5)

        # work location
        driver.find_element(By.ID, "onsite").click()
        time.sleep(0.5)

        # specializations
        try:
            driver.find_element(By.ID, "familyLaw").click()
        except Exception:
            pass
        time.sleep(0.5)

        # cover letter
        cl = driver.find_element(By.ID, "coverLetter")
        cl.clear()
        cl.send_keys("I am passionate about law and justice.")
        time.sleep(0.7)

        # resume upload - ensure path exists
        resume_input = driver.find_element(By.ID, "resume")
        resume_path = os.path.abspath(r"Z:\Basic Automation System\Amarila_Resume.pdf")
        if os.path.exists(resume_path):
            resume_input.send_keys(resume_path)
        else:
            print(f"Warning: resume not found at {resume_path}")
        time.sleep(0.6)

        # signature color (set via JS for reliability)
        color_el = driver.find_element(By.ID, "signatureColor")
        driver.execute_script("arguments[0].value = arguments[1]; arguments[0].dispatchEvent(new Event('input'));", color_el, "#353935")
        time.sleep(0.5)

        # availability date - use ISO format
        date_el = driver.find_element(By.ID, "availabilityDate")
        driver.execute_script("arguments[0].value = arguments[1]; arguments[0].dispatchEvent(new Event('change'));", date_el, "2026-01-01")
        time.sleep(0.5)

        # confidence level (range)
        range_el = driver.find_element(By.ID, "confidenceLevel")
        driver.execute_script("arguments[0].value = arguments[1]; arguments[0].dispatchEvent(new Event('input'));", range_el, 80)
        time.sleep(0.5)

        # portfolio
        pf = driver.find_element(By.ID, "portfolio")
        pf.clear()
        pf.send_keys("https://portfolio.com")
        time.sleep(0.5)

        print("Validation: All inputs are filled (or attempted).")
    except Exception as e:
        print(f"Error during validation: {e}")


def submit_form(driver):
    """Fill inputs and submit the form."""
    try:
        validate_inputs(driver)
        time.sleep(5)
        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
        print("Submission: Submit button clicked.")
    except Exception as e:
        print(f"Error during form submission: {e}")


def clear_fields(driver):
    try:
        driver.find_element(By.CSS_SELECTOR, "button[type='reset']").click()
        print("Clear: Reset button clicked.")
    except Exception as e:
        print(f"Error clearing the fields: {e}")


def main():
    # Set up the driver (assumes chromedriver is on PATH)
    driver = webdriver.Chrome()
    form_path = r"Z:\Basic Automation System\form-3.html"
    # Build a file:// URI so Chrome can load the local file reliably
    form_uri = "file:///" + os.path.abspath(form_path).replace('\\', '/')
    driver.get(form_uri)

    try:
        print("Starting validation and submission...")
        submit_form(driver)
        time.sleep(4)

        print("Reloading form and clearing...")
        driver.get(form_uri)
        time.sleep(1)
        clear_fields(driver)
        time.sleep(3)
    finally:
        driver.quit()
        print("Process completed.")


if __name__ == "__main__":
    main()
