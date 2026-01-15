print("keyboard.py loaded")  # DEBUG LINE

import pyautogui
import time

class KeyboardControl:
    @staticmethod
    def type_text(text):
        time.sleep(0.5)
        pyautogui.write(text)

    @staticmethod
    def press_key(key):
        time.sleep(0.2)
        pyautogui.press(key)
