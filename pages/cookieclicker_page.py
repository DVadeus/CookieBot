"""
Page Object que representa la pantalla del juego
"""
import os
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from dotenv import load_dotenv

load_dotenv()

class CookieClickerPage(BasePage):
    
    URL = os.getenv("BASE_URL")

    if not URL:
        raise Exception("BASE_URL environment variable is not set")
    
    LANGUAGE_MODAL = (By.ID, "prompt")
    SPANISH_BTN = (By.ID, "langSelect-ES")
    BIG_COOKIE = (By.ID, "bigCookie")

    def open(self):
        self.driver.get(self.URL)

    def select_spanish_if_prompted(self):
        if self.is_visible(self.LANGUAGE_MODAL):
            self.click(self.SPANISH_BTN)

    def game_is_loaded(self):
        self.is_visible(self.BIG_COOKIE, timeout = 10)
    