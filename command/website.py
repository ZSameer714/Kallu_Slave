from command.keyboard import KeyboardControl
from automation.browser import BrowserController


class OpenWebsite:
    last_site = None

    @staticmethod
    def process_command(command: str, speak):
        command = command.lower().strip()

        # -------------------------
        # 🆕 TAB COMMANDS (FIRST!)
        # -------------------------
        if "new tab" in command:
            speak("Opening new tab")
            BrowserController.open_new_tab()
            return True

        if "close tab" in command:
            speak("Closing tab")
            BrowserController.close_current_tab()
            return True

        if "next tab" in command:
            speak("Switching to next tab")
            BrowserController.switch_next_tab()
            return True

        if "previous tab" in command:
            speak("Switching to previous tab")
            BrowserController.switch_previous_tab()
            return True

        if "switch to tab" in command:
            words = command.split()
            for word in words:
                if word.isdigit():
                    index = int(word) - 1
                    if BrowserController.switch_to_tab(index):
                        speak(f"Switched to tab {word}")
                    else:
                        speak("Tab not found")
                    return True

        # -------------------------
        # 🎯 OPEN RESULT
        # -------------------------
        number_map = {
            "first": 1,
            "second": 2,
            "third": 3,
            "fourth": 4,
            "fifth": 5
        }

        for word in number_map:
            if word in command:
                speak(f"Opening {word} result")

                success = BrowserController.open_nth_result(number_map[word])

                if not success:
                    speak("No results found")

                return True

        # -------------------------
        # ⌨️ TYPE
        # -------------------------
        if command.startswith("type "):
            text = command.replace("type ", "").strip()
            speak("Typing")
            KeyboardControl.type_text(text)
            return True

        # -------------------------
        # 🔍 SEARCH
        # -------------------------
        if command.startswith("search"):
            BrowserController.start()

            is_youtube = any(word in command for word in ["youtube", "yt"])

            query = command.replace("search", "")
            query = query.replace("on youtube", "").replace("yt", "")
            query = query.strip()

            if not query:
                speak("What should I search?")
                return True

            if is_youtube:
                speak(f"Searching YouTube for {query}")
                BrowserController.search_youtube(query)
                OpenWebsite.last_site = "youtube"
            else:
                speak(f"Searching Google for {query}")
                BrowserController.search_google(query)
                OpenWebsite.last_site = "google"

            return True

        # -------------------------
        # 🌐 OPEN WEBSITE (LAST!)
        # -------------------------
        if command.startswith("open "):

            site = command.replace("open ", "").strip()

            # 🚫 PREVENT INVALID CASES
            if site in ["new tab", "tab"]:
                return False

            BrowserController.start()

            if "youtube" in site:
                speak("Opening YouTube")
                BrowserController.open_youtube()
                OpenWebsite.last_site = "youtube"
                return True

            if "google" in site:
                speak("Opening Google")
                BrowserController.open_google()
                OpenWebsite.last_site = "google"
                return True

            # fallback safe URL
            if "." in site:
                url = f"https://{site}"
            else:
                url = f"https://www.{site}.com"

            speak(f"Opening {site}")
            BrowserController.safe_get(url)

            OpenWebsite.last_site = site
            return True

        return False