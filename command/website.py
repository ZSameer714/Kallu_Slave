import webbrowser
from command.keyboard import KeyboardControl

class OpenWebsite:
    last_site = None

    @staticmethod
    def process_command(command: str, speak):
        command = command.lower()

        # -------------------------
        # detect "new tab" intent
        # -------------------------
        open_new_tab = "new tab" in command
        command = command.replace("in new tab", "").strip()

        # -------------------------
        # ⌨️ TYPE TEXT
        # -------------------------
        if command.startswith("type "):
            text = command.replace("type ", "").strip()

            if not text:
                speak("What should I type?")
                return True

            speak("Typing")
            KeyboardControl.type_text(text)
            return True

        # -------------------------
        # ⏎ PRESS KEYS
        # -------------------------
        if command in ["press enter", "hit enter"]:
            speak("Pressing enter")
            KeyboardControl.press_key("enter")
            return True

        if command in ["press tab", "hit tab"]:
            KeyboardControl.press_key("tab")
            return True

        if command in ["press backspace"]:
            KeyboardControl.press_key("backspace")
            return True

        # -------------------------
        # 🌐 OPEN WEBSITE
        # -------------------------
        if command.startswith("open "):
            site = command.replace("open ", "").strip()

            speak(f"Opening {site}")

            if "." in site:
                url = f"https://{site}"
            else:
                url = f"https://www.{site}.com"

            webbrowser.open(url, new=2 if open_new_tab else 0)
            OpenWebsite.last_site = site
            return True

        # -------------------------
        # 🔍 SEARCH
        # -------------------------
        if command.startswith("search"):
            query = (
                command.replace("search", "")
                .replace("this", "")
                .replace("on google", "")
                .replace("on youtube", "")
                .strip()
            )

            if not query:
                speak("What should I search?")
                return True

            # YouTube search if last site was YouTube
            if OpenWebsite.last_site == "youtube":
                speak(f"Searching YouTube for {query}")
                url = f"https://www.youtube.com/results?search_query={query}"
                webbrowser.open(url, new=2 if open_new_tab else 0)
                return True

            # Default Google search
            speak(f"Searching Google for {query}")
            url = f"https://www.google.com/search?q={query}"
            webbrowser.open(url, new=2 if open_new_tab else 0)
            OpenWebsite.last_site = "google"
            return True

        return False
