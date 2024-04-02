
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


# User Management Microservice runs on port 5000

base_url = "http://localhost:5000"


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


def teardown_module(module):
    driver.quit()


if __name__ == "__main__":
    pytest.main()