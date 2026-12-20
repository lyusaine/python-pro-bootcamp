import os
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from time import sleep

load_dotenv()

PROMISED_DOWN = 1000
PROMISED_UP = 1000
Y_EMAIL = os.environ["EMAIL"]
Y_PASSWORD = os.environ["PASSWORD"]
Y_LOGIN_URL = "https://app.100daysofpython.dev/services/y/login"
SPEED_TEST_URL = "https://www.speedtest.net/"

class InternetSpeedTwitterBot:
    def __init__(self, driver_path):
        self.driver = webdriver.Chrome()
        self.driver_path = driver_path
        self.up = 0
        self.down = 0


    def get_internet_speed(self):
        self.driver.get(self.driver_path)

        sleep(3)
        # handling GPDR pop-up
        reject_button = self.driver.find_element(By.ID, value="onetrust-reject-all-handler")
        reject_button.click()

        sleep(3)
        go_button = self.driver.find_element(By.CSS_SELECTOR, value="button.flex:nth-child(1)")
        go_button.click()

        sleep(60)
        # handling pop-up
        dismiss_button = self.driver.find_element(By.XPATH, value="/html/body/div[5]/div[3]/div/button")
        dismiss_button.click()

        sleep(1)
        self.down = self.driver.find_element(By.XPATH, value="//*[@id='root']/div[1]/div[1]/div/div[2]/div[2]/div[2]/div/div/div/div[1]/div[2]/div[2]/div[1]/div[1]/div/h3").text
        self.up = self.driver.find_element(By.XPATH, value="//*[@id='root']/div[1]/div[1]/div/div[2]/div[2]/div[2]/div/div/div/div[1]/div[2]/div[2]/div[1]/div[2]/div/h3").text


    def tweet_at_provider(self):
        self.driver.get(Y_LOGIN_URL)
        sleep(2)

        self.driver.find_element(By.NAME, value="email").send_keys(Y_EMAIL)
        password = self.driver.find_element(By.NAME, value="password")
        password.send_keys(Y_PASSWORD)
        password.send_keys(Keys.ENTER)

        sleep(3)
        tweet_compose = self.driver.find_element(By.CSS_SELECTOR, value="div[aria-label='Post text']")
        tweet = f"Hey Internet Provider, why is my speed {self.down}down/{self.up}up when I pay for {PROMISED_DOWN}down/{PROMISED_UP}up?!"
        tweet_compose.send_keys(tweet)

        sleep(2)
        tweet_button = self.driver.find_element(By.CSS_SELECTOR, value=".x-compose-form button")
        tweet_button.click()

        sleep(2)
        self.driver.quit()


bot = InternetSpeedTwitterBot(SPEED_TEST_URL)
bot.get_internet_speed()
bot.tweet_at_provider()
