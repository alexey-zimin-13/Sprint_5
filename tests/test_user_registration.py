import pytest
import random
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from..locators import *

class TestUserRegistration:

    def generate_email(self):
        random_number = random.randint(100000, 999999) 
        return f"alexey.zimin+{random_number}@mail.com"

    def test_user_registration(self, driver):
        wait = WebDriverWait(driver, 10)
        driver.get("https://qa-desk.stand.praktikum-services.ru/") 

        button_login = wait.until(EC.visibility_of_element_located((By.XPATH, BUTTON_LOGIN)))
        button_login.click()
        button_no_account = wait.until(EC.visibility_of_element_located((By.XPATH, BUTTON_NO_ACCOUNT)))
        button_no_account.click()        

        test_email = self.generate_email()

        input_email = wait.until(EC.visibility_of_element_located((By.XPATH, INPUT_EMAIL)))
        input_email.send_keys(test_email)

        input_pass = wait.until(EC.visibility_of_element_located((By.XPATH, INPUT_PASSWORD)))
        input_pass.send_keys("Test123")

        input_confirm_pass = wait.until(EC.visibility_of_element_located((By.XPATH, INPUT_CONFIRM_PASSWORD)))
        input_confirm_pass.send_keys("Test123")

        button_create = wait.until(EC.visibility_of_element_located((By.XPATH, BUTTON_CREATE_ACCOUNT)))
        button_create.click()

        wait.until(EC.invisibility_of_element_located((By.XPATH, BUTTON_CREATE_ACCOUNT)))                                       

        user_avatar = wait.until(EC.visibility_of_element_located((By.XPATH, USER_AVATAR)))
        user_name = wait.until(EC.visibility_of_element_located((By.XPATH, USER_NAME))).text

        assert user_avatar.is_displayed()
        assert user_name == "User."

    def test_invalid_email_registration(self, driver):
        wait = WebDriverWait(driver, 10)
        driver.get("https://qa-desk.stand.praktikum-services.ru/")

        button_login = wait.until(EC.visibility_of_element_located((By.XPATH, BUTTON_LOGIN)))
        button_login.click()
        button_no_account = wait.until(EC.visibility_of_element_located((By.XPATH, BUTTON_NO_ACCOUNT)))
        button_no_account.click()   

        input_email = wait.until(EC.visibility_of_element_located((By.XPATH, INPUT_EMAIL)))
        input_email.send_keys('alexey.zimin.mail.com')

        button_create = wait.until(EC.visibility_of_element_located((By.XPATH, BUTTON_CREATE_ACCOUNT)))
        button_create.click()

        show_error = wait.until(EC.visibility_of_element_located((By.XPATH, ERROR_MESSAGE)))
        email_border = driver.find_element(By.XPATH, INPUT_EMAIL_BORDER).value_of_css_property('border-color')
        pass_border = driver.find_element(By.XPATH, INPUT_PASSWORD_BORDER).value_of_css_property('border-color')
        conf_pass_border = driver.find_element(By.XPATH, INPUT_CONFIRM_PASSWORD_BORDER).value_of_css_property('border-color')

        assert email_border == 'rgb(255, 105, 114)'
        assert pass_border == 'rgb(255, 105, 114)'
        assert conf_pass_border == 'rgb(255, 105, 114)'
        assert show_error.is_displayed()

    def test_existing_user_registration(self, driver):
        wait = WebDriverWait(driver, 10)
        driver.get("https://qa-desk.stand.praktikum-services.ru/")

        button_login = wait.until(EC.visibility_of_element_located((By.XPATH, BUTTON_LOGIN)))
        button_login.click()
        button_no_account = wait.until(EC.visibility_of_element_located((By.XPATH, BUTTON_NO_ACCOUNT)))
        button_no_account.click()  

        input_email = wait.until(EC.visibility_of_element_located((By.XPATH, INPUT_EMAIL)))
        input_email.send_keys('alexey.zimin@mail.com')

        input_pass = wait.until(EC.visibility_of_element_located((By.XPATH, INPUT_PASSWORD)))
        input_pass.send_keys("Test123")

        input_confirm_pass = wait.until(EC.visibility_of_element_located((By.XPATH, INPUT_CONFIRM_PASSWORD)))
        input_confirm_pass.send_keys("Test123")

        button_create = wait.until(EC.visibility_of_element_located((By.XPATH, BUTTON_CREATE_ACCOUNT)))
        button_create.click()

        show_error = wait.until(EC.visibility_of_element_located((By.XPATH, ERROR_MESSAGE)))
        email_border = driver.find_element(By.XPATH, INPUT_EMAIL_BORDER).value_of_css_property('border-color')
        pass_border = driver.find_element(By.XPATH, INPUT_PASSWORD_BORDER).value_of_css_property('border-color')
        conf_pass_border = driver.find_element(By.XPATH, INPUT_CONFIRM_PASSWORD_BORDER).value_of_css_property('border-color')

        assert email_border == 'rgb(255, 105, 114)'
        assert pass_border == 'rgb(255, 105, 114)'
        assert conf_pass_border == 'rgb(255, 105, 114)'
        assert show_error.is_displayed()