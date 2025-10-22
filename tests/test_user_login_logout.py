import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from..locators import *

class TestUserLogin:

    def test_login(self, driver):
        wait = WebDriverWait(driver, 10)
        driver.get("https://qa-desk.stand.praktikum-services.ru/")
        button_login = wait.until(EC.visibility_of_element_located((By.XPATH, BUTTON_LOGIN)))
        button_login.click()

        input_email = wait.until(EC.visibility_of_element_located((By.XPATH, INPUT_EMAIL)))
        input_email.send_keys('alexey.zimin@mail.com')

        input_pass = wait.until(EC.visibility_of_element_located((By.XPATH, INPUT_PASSWORD)))
        input_pass.send_keys("Test123")

        button_login_modal = wait.until(EC.visibility_of_element_located((By.XPATH, BUTTON_LOGIN_MODAL)))
        button_login_modal.click()

        wait.until(EC.invisibility_of_element_located((By.XPATH, BUTTON_LOGIN_MODAL)))

        user_avatar = wait.until(EC.visibility_of_element_located((By.XPATH, USER_AVATAR)))
        user_name = wait.until(EC.visibility_of_element_located((By.XPATH, USER_NAME))).text

        assert user_avatar.is_displayed()
        assert user_name == "User."

class TestUserLogout:

    def test_logout(self, driver):
        wait = WebDriverWait(driver, 10)
        driver.get("https://qa-desk.stand.praktikum-services.ru/")
        button_login = wait.until(EC.visibility_of_element_located((By.XPATH, BUTTON_LOGIN)))
        button_login.click()

        input_email = wait.until(EC.visibility_of_element_located((By.XPATH, INPUT_EMAIL)))
        input_email.send_keys('alexey.zimin@mail.com')

        input_pass = wait.until(EC.visibility_of_element_located((By.XPATH, INPUT_PASSWORD)))
        input_pass.send_keys("Test123")

        button_login_modal = wait.until(EC.visibility_of_element_located((By.XPATH, BUTTON_LOGIN_MODAL)))
        button_login_modal.click()

        wait.until(EC.invisibility_of_element_located((By.XPATH, BUTTON_LOGIN_MODAL)))

        button_login = wait.until(EC.visibility_of_element_located((By.XPATH, BUTTON_LOGOUT)))
        button_login.click()

        wait.until(EC.invisibility_of_element_located((By.XPATH, USER_AVATAR)))
        wait.until(EC.invisibility_of_element_located((By.XPATH, USER_NAME)))

        button_registration = wait.until(EC.visibility_of_element_located((By.XPATH, BUTTON_LOGIN)))

        assert button_registration.is_displayed()

  