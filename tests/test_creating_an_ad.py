import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.select import Select
from..locators import *

class TestUnauthorizedAdCreation:
    def test_create_ad_unauthorized(self, driver):
        wait = WebDriverWait(driver, 10)
        driver.get("https://qa-desk.stand.praktikum-services.ru/")
        
        button_post = wait.until(EC.element_to_be_clickable((By.XPATH, BUTTON_POST_AD)))
        button_post.click()

        modal_error = wait.until(EC.visibility_of_element_located((By.XPATH, MODAL_LOGIN_ERROR)))
        assert modal_error.is_displayed()

class TestAuthorizedAdCreation:
    def test_create_ad_authorized(self, driver):
        wait = WebDriverWait(driver, 10)
        driver.get("https://qa-desk.stand.praktikum-services.ru/")
        
        button_login = wait.until(EC.visibility_of_element_located((By.XPATH, BUTTON_LOGIN)))
        button_login.click()

        email_input = wait.until(EC.visibility_of_element_located((By.XPATH, INPUT_EMAIL)))
        email_input.clear()
        email_input.send_keys('alexey.zimin@mail.com')
        
        password_input = wait.until(EC.visibility_of_element_located((By.XPATH, INPUT_PASSWORD)))
        password_input.clear()
        password_input.send_keys("Test123")
        
        button_login_modal = wait.until(EC.presence_of_element_located((By.XPATH, BUTTON_LOGIN_MODAL)))
        button_login_modal.click()

        wait.until(EC.invisibility_of_element_located((By.XPATH, LOGIN_MODAL)))

        button_post_ad = wait.until(EC.visibility_of_element_located((By.XPATH, BUTTON_POST_AD)))
        button_post_ad.click()

        title_input = wait.until(EC.visibility_of_element_located((By.XPATH, INPUT_AD_TITLE)))
        title_input.clear()
        title_input.send_keys("Большая книга")
        
        desc_input = wait.until(EC.visibility_of_element_located((By.XPATH, INPUT_AD_DESC)))
        desc_input.clear()
        desc_input.send_keys("Описание товара")
        
        price_input = wait.until(EC.visibility_of_element_located((By.XPATH, INPUT_AD_PRICE)))
        price_input.clear()
        price_input.send_keys("1000")
        
        cat_list_select = wait.until(EC.visibility_of_element_located((By.XPATH, SELECT_CAT_LIST)))
        cat_list_select.click()
        category_select = wait.until(EC.visibility_of_element_located((By.XPATH, SELECT_CATEGORY)))
        category_select.click()
        
        city_list_select = wait.until(EC.visibility_of_element_located((By.XPATH, SELECT_CITY_LIST)))
        city_list_select.click()
        city_select = wait.until(EC.visibility_of_element_located((By.XPATH, SELECT_CITY)))
        city_select.click()
        
        radio_button = wait.until(EC.visibility_of_element_located((By.XPATH, RADIO_STATE)))
        radio_button.click()
        
        button_publish = wait.until(EC.element_to_be_clickable((By.XPATH, BUTTON_PUBLISH)))
        button_publish.click()

        wait.until(EC.invisibility_of_element_located((By.XPATH, BUTTON_PUBLISH)))

        check_user_avatar = wait.until(EC.visibility_of_element_located((By.XPATH, USER_AVATAR)))
        check_user_avatar.click()

        title = wait.until(EC.visibility_of_element_located((By.XPATH, AD_TITLE))).text
        city = wait.until(EC.visibility_of_element_located((By.XPATH, AD_CITY))).text
        price = wait.until(EC.visibility_of_element_located((By.XPATH, AD_PRICE))).text
        
        assert title == 'Большая книга'
        assert city == 'Казань'
        assert price == '1 000 ₽'