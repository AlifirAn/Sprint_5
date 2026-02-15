import pytest
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.common.by import By
from locators import MainPage
from locators import LoginPageLocators

class TestLogin:
    def test_log_in_positive(self, driver, existing_user_email, existing_user_password): #в тесте используется статический емейл для гарантии существования и минимизации ресурсов
        driver.get("https://qa-desk.stand.praktikum-services.ru")

        #Нажать кнопку «Вход и регистрация»
        driver.find_element(*MainPage.LOGIN_OR_SIGNUP_BUTTON).click()

        #Заполнить все поля формы авторизации и нажать кнопку «Войти».
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(LoginPageLocators.LOG_IN_BUTTON))
        driver.find_element(*LoginPageLocators.EMAIL_FIELD).send_keys(existing_user_email)
        driver.find_element(*LoginPageLocators.PASSWORD_FIELD).send_keys(existing_user_password)
        driver.find_element(*LoginPageLocators.LOG_IN_BUTTON).click()
        
        #Проверить: произошёл переход на главную страницу, в правом верхнем углу около кнопки «Разместить объявление» отображается аватар пользователя и имя User.
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(MainPage.USER_AVATAR))
        avatar = driver.find_element(*MainPage.USER_AVATAR)
        name = driver.find_element(*MainPage.USER_NAME)
        
        assert avatar.is_displayed() and name.is_displayed() #проверку урла не делаю, т.к.он аналогичен тому, что в окне логина
        driver.find_element(*MainPage.LOG_OUT_BUTTON).click()