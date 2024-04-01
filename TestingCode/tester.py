import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import random as random
import string


service = Service(executable_path=r"C:\ProgramData\Microsoft\Windows\Start Menu\Programs\chrome")


driver = webdriver.Chrome(service=service)

base_url = "http://localhost:3000"

def test_registration_with_valid_details():
    driver.get(base_url + "/login")
    driver.find_element(By.NAME, "username").send_keys("testuser")
    driver.find_element(By.NAME, "password").send_keys("password123")
    driver.find_element(By.NAME, "email").send_keys("test@example.com")
    driver.find_element(By.NAME, "submit").click()
    
    assert "success" in driver.page_source or driver.current_url == base_url + "/login"

def test_registration_with_invalid_details():
    driver.get(base_url + "/register")
    driver.find_element(By.NAME, "username").send_keys("") 
    driver.find_element(By.NAME, "submit").click()
    
    assert "incomplete details" in driver.page_source

def test_login_with_valid_details():
    driver.get(base_url + "/login")
    driver.find_element(By.NAME, "user_id").send_keys("valid_user_id")
    driver.find_element(By.NAME, "password").send_keys("valid_password")
    driver.find_element(By.NAME, "submit").click()
    
    assert "Logout" in driver.page_source

def test_login_with_wrong_password():
    driver.get(base_url + "/login")
    driver.find_element(By.NAME, "user_id").send_keys("valid_user_id")
    driver.find_element(By.NAME, "password").send_keys("wrong_password")
    driver.find_element(By.NAME, "submit").click()
    
    assert "wrong password" in driver.page_source

def test_login_with_null_user_id():
    driver.get(base_url + "/login")
    driver.find_element(By.NAME, "user_id").send_keys("")
    driver.find_element(By.NAME, "password").send_keys("valid_password")
    driver.find_element(By.NAME, "submit").click()
    
    assert "no user id" in driver.page_source

def test_login_with_admin_credentials():
    driver.get(base_url + "/login")
    driver.find_element(By.NAME, "user_id").send_keys("admin")
    driver.find_element(By.NAME, "password").send_keys("Admin@123")
    driver.find_element(By.NAME, "submit").click()
    

    assert "Admin Dashboard" in driver.page_source

def test_login_with_patient_credentials():
    driver.get(base_url + "/login")
    driver.find_element(By.NAME, "user_id").send_keys("patient")
    driver.find_element(By.NAME, "password").send_keys("Patient@123")
    driver.find_element(By.NAME, "submit").click()
    

    assert "Patient Dashboard" in driver.page_source

def test_login_with_provider_credentials():
    driver.get(base_url + "/login")
    driver.find_element(By.NAME, "user_id").send_keys("provider")
    driver.find_element(By.NAME, "password").send_keys("Provider@123")
    driver.find_element(By.NAME, "submit").click()
    

    assert "Provider Dashboard" in driver.page_source

# Helper functions to generate random data
def random_string(length=10):
    return ''.join(random.choice(string.ascii_letters) for _ in range(length))

def random_digits(length=4):
    return ''.join(random.choice(string.digits) for _ in range(length))

def random_date():
    return "2024-01-{:02d}".format(random.randint(1, 3))

def random_time():
    return "{:02d}:00".format(random.randint(9, 17))

def random_id(length=4):
    return ''.join(random.choice(string.digits) for _ in range(length))


def test_book_appointment():
    driver.get(base_url + "/book-appointment")
    patient_id = random_id()
    available_slot = "2024-01-02T10:00"  
    provider_id = random_id()
    driver.find_element(By.NAME, "patient_id").send_keys(patient_id)
    driver.find_element(By.NAME, "available_slot").send_keys(available_slot)
    driver.find_element(By.NAME, "provider_id").send_keys(provider_id)
    driver.find_element(By.NAME, "book").click()

    assert "Appointment booked" in driver.page_source

def test_cancel_appointment():
    driver.get(base_url + "/my-appointments")
    cancel_buttons = driver.find_elements(By.CLASS_NAME, "cancel-appointment")
    if cancel_buttons:
        cancel_buttons[0].click()

        assert "Appointment canceled" in driver.page_source
    else:
        pytest.fail("No cancel button found")

def test_update_appointment():
    driver.get(base_url + "/my-appointments")
    update_buttons = driver.find_elements(By.CLASS_NAME, "update-appointment")
    if update_buttons:
        update_buttons[0].click()
        test_book_appointment()

        assert "Appointment updated" in driver.page_source
    else:
        pytest.fail("No update button found")


def test_new_payment_with_details():
    driver.get(base_url + "/patient/new-payment")
    driver.find_element(By.NAME, "card_number").send_keys(random_digits(16))
    driver.find_element(By.NAME, "cvv").send_keys(random_digits(3))
    driver.find_element(By.NAME, "amount").send_keys("100")
    driver.find_element(By.NAME, "card_name").send_keys(random_string(10))
    driver.find_element(By.NAME, "card_date").send_keys(random_date())
    driver.find_element(By.NAME, "submit").click()

def test_new_payment_missing_details():
    driver.get(base_url + "/patient/new-payment")
    driver.find_element(By.NAME, "submit").click()

def test_display_all_payments_admin_page():
    driver.get(base_url + "/admin/payments")


def random_string(length=10):
    return ''.join(random.choice(string.ascii_letters) for i in range(length))

def random_digits(length=8):
    return ''.join(random.choice(string.digits) for i in range(length))

def random_date():
    return "2024-01-{:02d}".format(random.randint(1, 28))

def test_admit_patient_with_valid_id():
    driver.get(base_url + "/admin/admit-patient")
    driver.find_element(By.NAME, "patient_id").send_keys(random_digits())
    driver.find_element(By.NAME, "admission_date").send_keys(random_date())
    driver.find_element(By.NAME, "reason").send_keys(random_string(20))
    driver.find_element(By.NAME, "submit").click()
    

    success_message = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "success"))
    )
    assert "Admitted" in success_message.text

def test_admit_patient_with_invalid_id():
    driver.get(base_url + "/admin/admit-patient")
    driver.find_element(By.NAME, "patient_id").send_keys("invalid_id")
    driver.find_element(By.NAME, "submit").click()

    error_message = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "error"))
    )
    assert "No patient found" in error_message.text

def test_admit_patient_incomplete_details():
    driver.get(base_url + "/admin/admit-patient")
    driver.find_element(By.NAME, "submit").click()
    
    error_message = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "error"))
    )
    assert "Please enter all details" in error_message.text

def test_discharge_patient_with_valid_admission_id():
    driver.get(base_url + "/admin/discharge-patient")
    driver.find_element(By.NAME, "admission_id").send_keys(random_digits())
    driver.find_element(By.NAME, "discharge_date").send_keys(random_date())
    driver.find_element(By.NAME, "notes").send_keys(random_string(50))
    driver.find_element(By.NAME, "submit").click()

    success_message = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "success"))
    )
    assert "Successfully discharged" in success_message.text

def test_discharge_patient_with_invalid_admission_id():
    driver.get(base_url + "/admin/discharge-patient")
    driver.find_element(By.NAME, "admission_id").send_keys("invalid_id")
    driver.find_element(By.NAME, "submit").click()

    error_message = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "error"))
    )
    assert "No admitted patient" in error_message.text

def test_discharge_patient_incomplete_details():
    driver.get(base_url + "/admin/discharge-patient")
    driver.find_element(By.NAME, "submit").click()

    error_message = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "error"))
    )
    assert "Complete the form" in error_message.text


def teardown_module(module):
    driver.quit()


if __name__ == "__main__":
    pytest.main()