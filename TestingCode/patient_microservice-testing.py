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

'''
Patient Microservice runs on port 5001
'''

base_url = "http://localhost:5001"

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


def teardown_module(module):
    driver.quit()


if __name__ == "__main__":
    pytest.main()