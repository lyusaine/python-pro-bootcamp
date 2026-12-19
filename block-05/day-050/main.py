import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import ElementClickInterceptedException, NoSuchElementException
from dotenv import load_dotenv
from time import sleep

load_dotenv()

tindog_token = os.environ["TINDOG_TOKEN"]
TINDOG_URL = f"https://app.100daysofpython.dev/services/tindog/u/{tindog_token}"
FACEBARK_EMAIL = "any-email@example.com"
FACEBARK_PASSWORD = "anything"

driver = webdriver.Chrome()
driver.get(TINDOG_URL)

sleep(2)
login_button = driver.find_element(By.XPATH, value="//*[text()='Log in']")
login_button.click()

sleep(1)
facebark_button = driver.find_element(By.CLASS_NAME, value="btn-facebark")
facebark_button.click()

sleep(2)
base_window = driver.window_handles[0]
facebark_window = driver.window_handles[1]
driver.switch_to.window(facebark_window)
print(driver.title)

email = driver.find_element(By.ID, value="email")
password = driver.find_element(By.ID, value="pass")
email.send_keys(FACEBARK_EMAIL)
password.send_keys(FACEBARK_PASSWORD)
password.send_keys(Keys.ENTER)

sleep(2)
driver.switch_to.window(base_window)
print(driver.title)

sleep(3)
allow_location = driver.find_element(By.XPATH, value="//button[text()='Allow']")
allow_location.click()

sleep(1)
not_interested = driver.find_element(By.XPATH, value="//button[text()='Not interested']")
not_interested.click()

sleep(1)
accept_cookies = driver.find_element(By.XPATH, value="//button[text()='I Accept']")
accept_cookies.click()

for n in range(20):
    sleep(1)
    try:
        like_button = driver.find_element(By.CLASS_NAME, value="btn-like")
        like_button.click()
    except ElementClickInterceptedException:
        try:
            driver.find_element(By.CSS_SELECTOR, value=".match-popup a").click()
        except NoSuchElementException:
            sleep(2)
    except NoSuchElementException:
        sleep(2)

driver.quit()
