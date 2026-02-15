from selenium.webdriver.common.by import By

class MainPage:
    LOGIN_OR_SIGNUP_BUTTON = (By.XPATH, "//button[text()='Вход и регистрация']")
    USER_AVATAR = (By.CLASS_NAME, "circleSmall")
    USER_NAME = (By.CLASS_NAME, "profileText.name")
    LOG_OUT_BUTTON =  (By.CLASS_NAME, "spanGlobal.btnSmall")
    CREATE_AD_BUTTON = (By.CLASS_NAME, "buttonPrimary.inButtonText.undefined.inButtonText")
    MODAL_UNAUTHORIZED = (By.XPATH, "//form[@class='popUp_shell__LuyqR']/div[1]/h1[text()='Чтобы разместить объявление, авторизуйтесь']")

class LoginPageLocators:
    NO_ACCOUNT_BUTTON = (By.XPATH, "//button[text()='Нет аккаунта']")
    EMAIL_FIELD = (By.CSS_SELECTOR, "input[placeholder='Введите Email']")
    PASSWORD_FIELD = (By.CSS_SELECTOR, "input[placeholder='Пароль']")
    LOG_IN_BUTTON = (By.XPATH, "//button[text()='Войти']")

class SignUpPageLocators:
    EMAIL_FIELD = (By.CSS_SELECTOR, "input[placeholder='Введите Email']")
    PASSWORD_FIELD = (By.CSS_SELECTOR, "input[placeholder='Пароль']")
    REPEAT_PASSWORD_FIELD = (By.CSS_SELECTOR, "input[placeholder='Повторите пароль']")
    CREATE_ACCOUNT_BUTTON = (By.XPATH, "//button[text()='Создать аккаунт']")
    WRONG_EMAIL_FIELD = (By.XPATH, "//div[@class='popUp_inputColumn__RgD8n']/div[1]/div/div[@class='input_inputError__fLUP9']")
    WRONG_EMAIL_ERROR = (By.XPATH, "//div[@class='popUp_inputColumn__RgD8n']/div[1]/span[text()='Ошибка']")
    WRONG_PASSWORD_FIELD = (By.XPATH, "//div[@class='popUp_inputColumn__RgD8n']/div[2]/div/div[@class='input_inputError__fLUP9']")
    WRONG_REPEAT_PASSWORD_FIELD = (By.XPATH, "//div[@class='popUp_inputColumn__RgD8n']/div[3]/div/div[@class='input_inputError__fLUP9']")

class CreateAdPageLocators:
    NAME_AD_FIELD = (By.CSS_SELECTOR, "input[placeholder='Название']")
    DESCRIPTION_AD_FIELD = (By.CSS_SELECTOR, "textarea[placeholder='Описание товара']")
    PRICE_AD_FIELD = (By.CSS_SELECTOR, "input[placeholder='Стоимость']")
    CATEGORY_BUTTON = (By.XPATH, "//*[@id='root']/div/div[2]/div/form/div[2]/div[2]/div[1]/button")
    CATEGORY_ITEM = (By.XPATH, "//*[@id='root']/div/div[2]/div/form/div[2]/div[2]/div[2]/button[4]")
    CITY_BUTTON = (By.XPATH, "//*[@id='root']/div/div[2]/div/form/div[3]/div[1]/button")
    CITY_ITEM = (By.XPATH, "//*[@id='root']/div/div[2]/div/form/div[3]/div[2]/button[2]")
    CONDITION_BUTTON = (By.CLASS_NAME, "radioUnput_inputRegular__FbVbr")
    PUBLISH_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")

class ProfilePageLocators:
    MY_ADS_HEADER = (By.XPATH, "//h1[text()='Мои объявления']")
    LAST_AD_PRICE = (By.XPATH, "//div[@class='profilePage_gridAndPaginaton__togPs']/div[1]/div[last()]/div/div[2]/h2")
    COUNT_PAGES = (By.XPATH, "//div[@class='profilePage_gridAndPaginaton__togPs']/div[2]/p")
    PAGE_UP = (By.CLASS_NAME, "arrowButton.arrowButton--right.undefined")