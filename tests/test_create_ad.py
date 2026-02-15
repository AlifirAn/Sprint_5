import pytest
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.common.by import By
from locators import MainPage
from locators import LoginPageLocators
from locators import CreateAdPageLocators
from locators import ProfilePageLocators


class TestCreateAdd:
    def test_create_add_unauthorized_user_show_modal(self, driver):
        driver.get("https://qa-desk.stand.praktikum-services.ru")

        #Нажать кнопку «Разместить объявление».
        driver.find_element(*MainPage.CREATE_AD_BUTTON).click()
        
        #Проверить: отображается модальное окно с заголовком «Чтобы разместить объявление, авторизуйтесь».
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(MainPage.MODAL_UNAUTHORIZED))
        modal_unauthorized = driver.find_element(*MainPage.MODAL_UNAUTHORIZED)
        
        assert modal_unauthorized.is_displayed()

    def test_create_add_authorized_user_positive(self, driver, existing_user_email, existing_user_password): #в тесте используется статический емейл для гарантии существования и минимизации ресурсов
        driver.get("https://qa-desk.stand.praktikum-services.ru")

        #Авторизоваться под заранее созданным пользователем.
        driver.find_element(*MainPage.LOGIN_OR_SIGNUP_BUTTON).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(LoginPageLocators.LOG_IN_BUTTON))
        driver.find_element(*LoginPageLocators.EMAIL_FIELD).send_keys(existing_user_email)
        driver.find_element(*LoginPageLocators.PASSWORD_FIELD).send_keys(existing_user_password)
        driver.find_element(*LoginPageLocators.LOG_IN_BUTTON).click()
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(MainPage.USER_AVATAR))

        #Заполнить все поля формы: «Название», «Описание товара», «Стоимость» — стоимость должна быть указана в числовом формате.
        driver.find_element(*MainPage.CREATE_AD_BUTTON).click()
        driver.find_element(*CreateAdPageLocators.NAME_AD_FIELD).send_keys("Объявление Алифир")
        driver.find_element(*CreateAdPageLocators.DESCRIPTION_AD_FIELD).send_keys("Объявление Алифир - спринт 29")
        driver.find_element(*CreateAdPageLocators.PRICE_AD_FIELD).send_keys(500)
        
        #Выбрать из Dropdown «Категорию» и «Город».
        driver.find_element(*CreateAdPageLocators.CATEGORY_BUTTON).click()
        driver.find_element(*CreateAdPageLocators.CATEGORY_ITEM).click()
        driver.find_element(*CreateAdPageLocators.CITY_BUTTON).click()
        driver.find_element(*CreateAdPageLocators.CITY_ITEM).click()

        #Выбрать RabioButton «Состояние товара».
        driver.find_element(*CreateAdPageLocators.CONDITION_BUTTON).click()

        #Нажать кнопку «Опубликовать».
        driver.find_element(*CreateAdPageLocators.PUBLISH_BUTTON).click()

        #Перейти в профиль пользователя.
        driver.get("https://qa-desk.stand.praktikum-services.ru/profile")

        #Проверить: в блоке «Мои объявления» отображается созданное объявление.
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(ProfilePageLocators.PAGE_UP))
        my_ads_page_up =  driver.find_element(*ProfilePageLocators.PAGE_UP)
        driver.execute_script("arguments[0].scrollIntoView();", my_ads_page_up)
        pages = driver.find_element(*ProfilePageLocators.COUNT_PAGES).text
        last_page = int(pages[5:])
        for i in range(last_page - 1):
            my_ads_page_up.click()

        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(ProfilePageLocators.LAST_AD_PRICE))
        assert driver.find_element(*ProfilePageLocators.LAST_AD_PRICE).text == "500 ₽"
