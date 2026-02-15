import pytest
from selenium import webdriver
import random
import string

@pytest.fixture
def random_email():
    username = ''.join(random.choices(string.ascii_lowercase, k=10))
    domain = ''.join(random.choices(string.ascii_lowercase, k=5))
    email = f"{username}@{domain}.com"
    return email

@pytest.fixture
def random_wrong_email():
    username = ''.join(random.choices(string.ascii_lowercase, k=10))
    domain = ''.join(random.choices(string.ascii_lowercase, k=5))
    wrong_email = f"{username}@{domain}"
    return wrong_email

@pytest.fixture
def existing_user_email():
    email = "alifir_29@gmail.com"
    return email

@pytest.fixture
def existing_user_password():
    password = "alifir_29"
    return password

@pytest.fixture(scope="function")
def driver():
    driver = webdriver.Chrome()
    #driver.implicitly_wait(10) 
    yield driver
    driver.quit()
