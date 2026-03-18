from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
print("🔥 THIS browser.py IS LOADED FROM:", __file__)

class BrowserController:
    driver = None
    last_page = None
    current_tab = None

    # -------------------------
    # START DRIVER
    # -------------------------
    @staticmethod
    def start():
        try:
            if BrowserController.driver is not None:
                BrowserController.driver.current_url
                return
        except:
            BrowserController.driver = None

        options = Options()
        options.add_argument("user-data-dir=C:/AI-Browser")

        BrowserController.driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()),
            options=options
        )

        BrowserController.driver.maximize_window()
        BrowserController.current_tab = BrowserController.driver.current_window_handle

    # -------------------------
    # 🆕 TAB CONTROL
    # -------------------------
    @staticmethod
    def open_new_tab():
        BrowserController.start()
        driver = BrowserController.driver

        driver.execute_script("window.open('https://www.google.com/');")  # open blank tab
        tabs = driver.window_handles

        driver.switch_to.window(tabs[-1])  # switch to new tab
        BrowserController.current_tab = tabs[-1]

    @staticmethod
    def close_current_tab():
        BrowserController.start()
        driver = BrowserController.driver

        driver.close()

        tabs = driver.window_handles
        if tabs:
            driver.switch_to.window(tabs[-1])
            BrowserController.current_tab = tabs[-1]

    @staticmethod
    def switch_to_tab(index):
        BrowserController.start()
        tabs = BrowserController.driver.window_handles

        if 0 <= index < len(tabs):
            BrowserController.driver.switch_to.window(tabs[index])
            BrowserController.current_tab = tabs[index]
            return True
        return False

    @staticmethod
    def switch_next_tab():
        BrowserController.start()
        driver = BrowserController.driver
        tabs = driver.window_handles

        current = driver.current_window_handle
        i = tabs.index(current)
        next_index = (i + 1) % len(tabs)

        driver.switch_to.window(tabs[next_index])
        BrowserController.current_tab = tabs[next_index]

    @staticmethod
    def switch_previous_tab():
        BrowserController.start()
        driver = BrowserController.driver
        tabs = driver.window_handles

        current = driver.current_window_handle
        i = tabs.index(current)
        prev_index = (i - 1) % len(tabs)

        driver.switch_to.window(tabs[prev_index])
        BrowserController.current_tab = tabs[prev_index]

    # -------------------------
    # SAFE TAB USAGE
    # -------------------------
    @staticmethod
    def use_active_tab():
        BrowserController.start()
        driver = BrowserController.driver
        tabs = driver.window_handles

        if BrowserController.current_tab in tabs:
            driver.switch_to.window(BrowserController.current_tab)
        else:
            driver.switch_to.window(tabs[-1])
            BrowserController.current_tab = tabs[-1]

    # -------------------------
    # SAFE NAVIGATION
    # -------------------------
    @staticmethod
    def safe_get(url):
        BrowserController.use_active_tab()

        try:
            BrowserController.driver.get(url)
        except:
            BrowserController.driver = None
            BrowserController.start()
            BrowserController.use_active_tab()
            BrowserController.driver.get(url)

    # -------------------------
    # OPEN
    # -------------------------
    @staticmethod
    def open_google():
        BrowserController.safe_get("https://www.google.com")
        BrowserController.last_page = "google"

    @staticmethod
    def open_youtube():
        BrowserController.safe_get("https://www.youtube.com")
        BrowserController.last_page = "youtube"

    # -------------------------
    # SEARCH
    # -------------------------
    @staticmethod
    def search_google(query):
        BrowserController.safe_get(f"https://www.google.com/search?q={query}")
        BrowserController.last_page = "google"

    @staticmethod
    def search_youtube(query):
        BrowserController.safe_get(f"https://www.youtube.com/results?search_query={query}")
        BrowserController.last_page = "youtube"

    # -------------------------
    # OPEN RESULT
    # -------------------------
    @staticmethod
    def open_nth_result(n):
        BrowserController.use_active_tab()
        wait = WebDriverWait(BrowserController.driver, 10)

        try:
            if BrowserController.last_page == "google":
                results = wait.until(
                    EC.presence_of_all_elements_located((By.CSS_SELECTOR, "a h3"))
                )

            elif BrowserController.last_page == "youtube":
                results = wait.until(
                    EC.presence_of_all_elements_located((By.ID, "video-title"))
                )
            else:
                return False

            if len(results) >= n:
                results[n - 1].click()
                return True

        except Exception as e:
            print("Error:", e)
            return False

        return False