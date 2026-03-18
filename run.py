from main.voice import speak, listen
from command.website import OpenWebsite
from automation.browser import BrowserController

# 🔥 START SELENIUM IMMEDIATELY
BrowserController.start()
BrowserController.open_google()

speak("Assistant started")

while True:
    command = listen()

    if not command:
        continue

    if command in ["exit", "quit", "stop listening"]:
        speak("Goodbye")
        break

    handled = OpenWebsite.process_command(command, speak)

    if not handled:
        speak("Command not recognized")