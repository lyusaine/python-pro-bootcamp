import os
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import ElementClickInterceptedException
from time import sleep

load_dotenv()

EMAIL_ACCOUNT = os.environ["EMAIL"]
PASSWORD_ACCOUNT = os.environ["PASSWORD"]
SIMILAR_INSTA_ACCOUNT = "chefsteps"
BASE_URL = "https://app.100daysofpython.dev/services/share-a-naan"

class InstaFollowers:

    def __init__(self):
        chrome_options = webdriver.ChromeOptions()
        chrome_options.add_experimental_option("detach", True)
        self.driver = webdriver.Chrome(options=chrome_options)


    def login(self):
        self.driver.get(f"{BASE_URL}/login")
        sleep(2)

        # handling cookie banner
        decline = self.driver.find_element(By.XPATH, "//button[contains(text(), 'Decline')]")
        if decline:
            decline.click()

        username_input = self.driver.find_element(By.NAME, "username")
        password_input = self.driver.find_element(By.NAME, "password")
        username_input.send_keys(EMAIL_ACCOUNT)
        password_input.send_keys(PASSWORD_ACCOUNT)
        sleep(1)
        password_input.send_keys(Keys.ENTER)
        sleep(2)

        # Dismiss "Save your login info?" → "Not now"
        save_info = self.driver.find_elements(By.XPATH, "//div[contains(text(), 'Not now')]")
        if save_info:
            save_info[0].click()
        sleep(1)

        # Dismiss "Turn on notifications" → "Not Now"
        notifications = self.driver.find_elements(By.XPATH, "//button[contains(text(), 'Not Now')]")
        if notifications:
            notifications[0].click()


    def find_followers(self):
        self.driver.get(f"{BASE_URL}/u/{SIMILAR_INSTA_ACCOUNT}/followers")
        sleep(2)

        # The scrollable element inside the followers dialog
        modal = self.driver.find_element(By.CSS_SELECTOR, ".followers-scroll")
        for _ in range(10):
            # "scroll this element to the bottom" → loads the next batch of followers
            self.driver.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight", modal)
            sleep(1)


    def follow(self):
        all_buttons = self.driver.find_elements(By.CSS_SELECTOR, ".followers-scroll button")
        for button in all_buttons:
            try:
                button.click()
                sleep(1)
            except ElementClickInterceptedException:
                # An "Unfollow?" dialog opened (you already follow this account)
                cancel = self.driver.find_element(By.XPATH, "//button[contains(text(), 'Cancel')]")
                cancel.click()


bot = InstaFollowers()
bot.login()
bot.find_followers()
bot.follow()
