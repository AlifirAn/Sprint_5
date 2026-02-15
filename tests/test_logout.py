import pytest
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.common.by import By
from locators import MainPage
from locators import LoginPageLocators

class TestLogout:
    def test_log_out_positive(self, driver, existing_user_email, existing_user_password): #в тесте используется статический емейл для гарантии существования и минимизации ресурсов
        driver.get("https://qa-desk.stand.praktikum-services.ru")

        #Авторизоваться под заранее созданным пользователем.
        driver.find_element(*MainPage.LOGIN_OR_SIGNUP_BUTTON).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(LoginPageLocators.LOG_IN_BUTTON))
        driver.find_element(*LoginPageLocators.EMAIL_FIELD).send_keys(existing_user_email)
        driver.find_element(*LoginPageLocators.PASSWORD_FIELD).send_keys(existing_user_password)
        driver.find_element(*LoginPageLocators.LOG_IN_BUTTON).click()

        #Нажать кнопку «Выйти».
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(MainPage.LOG_OUT_BUTTON))
        driver.find_element(*MainPage.LOG_OUT_BUTTON).click()
        
        #Проверить: аватар пользователя и имя User больше не отображается в правом верхнем углу около кнопки «Разместить объявление», там теперь отображается кнопка «Вход и регистрация».
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(MainPage.LOGIN_OR_SIGNUP_BUTTON))
        login_signup_button = driver.find_element(*MainPage.LOGIN_OR_SIGNUP_BUTTON)
        
        assert login_signup_button.is_displayed()