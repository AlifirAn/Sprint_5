import pytest
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.common.by import By
from locators import MainPage
from locators import LoginPageLocators
from locators import SignUpPageLocators

class TestSignup:
    def test_sign_up_positive(self, driver, random_email):
        driver.get("https://qa-desk.stand.praktikum-services.ru")

        #Нажать кнопку «Вход и регистрация»
        driver.find_element(*MainPage.LOGIN_OR_SIGNUP_BUTTON).click()

        #Нажать кнопку «Нет аккаунта»
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(LoginPageLocators.NO_ACCOUNT_BUTTON))
        driver.find_element(*LoginPageLocators.NO_ACCOUNT_BUTTON).click()

        #Заполнить все поля формы регистрации и нажать кнопку «Создать аккаунт»
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(SignUpPageLocators.CREATE_ACCOUNT_BUTTON))
        driver.find_element(*SignUpPageLocators.EMAIL_FIELD).send_keys(random_email)
        driver.find_element(*SignUpPageLocators.PASSWORD_FIELD).send_keys(1234567890)
        driver.find_element(*SignUpPageLocators.REPEAT_PASSWORD_FIELD).send_keys(1234567890)
        driver.find_element(*SignUpPageLocators.CREATE_ACCOUNT_BUTTON).click()
        
        #Проверить: произошёл переход на главную страницу, в правом верхнем углу около кнопки «Разместить объявление» отображается аватар пользователя и имя User.
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(MainPage.USER_NAME))
        avatar = driver.find_element(*MainPage.USER_AVATAR)
        name = driver.find_element(*MainPage.USER_NAME)

        assert avatar.is_displayed() and name.is_displayed()
        driver.find_element(*MainPage.LOG_OUT_BUTTON).click()

    def test_sign_up_with_wrong_mask_email_failed(self, driver, random_wrong_email):
        driver.get("https://qa-desk.stand.praktikum-services.ru")

        #Нажать кнопку «Вход и регистрация»
        driver.find_element(*MainPage.LOGIN_OR_SIGNUP_BUTTON).click()

        #Нажать кнопку «Нет аккаунта»
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(LoginPageLocators.NO_ACCOUNT_BUTTON))
        driver.find_element(*LoginPageLocators.NO_ACCOUNT_BUTTON).click()

        #Заполнить поле Email формы регистрации и нажать кнопку «Создать аккаунт».
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(SignUpPageLocators.CREATE_ACCOUNT_BUTTON))
        driver.find_element(*SignUpPageLocators.EMAIL_FIELD).send_keys(random_wrong_email)
        driver.find_element(*SignUpPageLocators.CREATE_ACCOUNT_BUTTON).click()
        
        #Проверить: поля Email, «Пароль», «Повторите пароль» выделены красным, под полем Email отображается сообщение «Ошибка».
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(SignUpPageLocators.WRONG_EMAIL_ERROR))
        failed_email = driver.find_element(*SignUpPageLocators.WRONG_EMAIL_FIELD)
        failed_email_error = driver.find_element(*SignUpPageLocators.WRONG_EMAIL_ERROR)
        failed_password = driver.find_element(*SignUpPageLocators.WRONG_PASSWORD_FIELD)
        failed_repeat_password = driver.find_element(*SignUpPageLocators.WRONG_REPEAT_PASSWORD_FIELD)
        
        assert failed_email.is_displayed() and failed_email_error.is_displayed() and failed_password.is_displayed() and failed_repeat_password.is_displayed()

    def test_sign_up_existing_user_failed(self, driver, existing_user_email, existing_user_password): #в тесте используется статический емейл для гарантии существования и минимизации ресурсов
        driver.get("https://qa-desk.stand.praktikum-services.ru")

        #Нажать кнопку «Вход и регистрация»
        driver.find_element(*MainPage.LOGIN_OR_SIGNUP_BUTTON).click()

        #Нажать кнопку «Нет аккаунта»
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(LoginPageLocators.NO_ACCOUNT_BUTTON))
        driver.find_element(*LoginPageLocators.NO_ACCOUNT_BUTTON).click()

        #Заполнить все поля формы регистрации данными уже существующего в системе пользователя и нажать кнопку «Создать аккаунт».
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(SignUpPageLocators.CREATE_ACCOUNT_BUTTON))
        driver.find_element(*SignUpPageLocators.EMAIL_FIELD).send_keys(existing_user_email)
        driver.find_element(*SignUpPageLocators.PASSWORD_FIELD).send_keys(existing_user_password)
        driver.find_element(*SignUpPageLocators.REPEAT_PASSWORD_FIELD).send_keys(existing_user_password)
        driver.find_element(*SignUpPageLocators.CREATE_ACCOUNT_BUTTON).click()
        
        #Проверить: поля Email, «Пароль», «Повторите пароль» выделены красным, под полем Email отображается сообщение «Ошибка».
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(SignUpPageLocators.WRONG_EMAIL_ERROR))
        failed_email = driver.find_element(*SignUpPageLocators.WRONG_EMAIL_FIELD)
        failed_email_error = driver.find_element(*SignUpPageLocators.WRONG_EMAIL_ERROR)
        failed_password = driver.find_element(*SignUpPageLocators.WRONG_PASSWORD_FIELD)
        failed_repeat_password = driver.find_element(*SignUpPageLocators.WRONG_REPEAT_PASSWORD_FIELD)
        
        assert failed_email.is_displayed() and failed_email_error.is_displayed() and failed_password.is_displayed() and failed_repeat_password.is_displayed()