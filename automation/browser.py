from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time


class BrowserController:
    driver = None
    last_page = None   # "google" or "youtube"

    @staticmethod
    def start():
        if BrowserController.driver is None:
            BrowserController.driver = webdriver.Chrome(
                service=Service(ChromeDriverManager().install())
            )

    # ---------- OPEN ----------
    @staticmethod
    def open_google():
        BrowserController.start()
        BrowserController.driver.get("https://www.google.com")
        BrowserController.last_page = "google"

    @staticmethod
    def open_youtube():
        BrowserController.start()
        BrowserController.driver.get("https://www.youtube.com")
        BrowserController.last_page = "youtube"

    # ---------- SEARCH ----------
    @staticmethod
    def search_google(query):
        BrowserController.start()
        BrowserController.driver.get(
            f"https://www.google.com/search?q={query}"
        )
        BrowserController.last_page = "google"

    @staticmethod
    def search_youtube(query):
        BrowserController.start()
        BrowserController.driver.get(
            f"https://www.youtube.com/results?search_query={query}"
        )
        BrowserController.last_page = "youtube"

    # ---------- OPEN FIRST LINK ----------
    @staticmethod
    def open_first_link():
        time.sleep(2)

        if BrowserController.last_page == "google":
            results = BrowserController.driver.find_elements(By.CSS_SELECTOR, "a h3")
            if results:
                results[0].click()
                return True

        if BrowserController.last_page == "youtube":
            videos = BrowserController.driver.find_elements(By.ID, "video-title")
            if videos:
                videos[0].click()
                return True

        return False
