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
Admin Microservice runs on port 5002
'''

base_url = "http://localhost:5002"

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