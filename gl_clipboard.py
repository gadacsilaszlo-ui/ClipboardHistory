import pyperclip
from datetime import datetime


class GLClipboard:

    def __init__(self):
        try:
            self.last_clipboard = pyperclip.paste()
        except pyperclip.PyperclipException:
            self.last_clipboard = ""
        self.history = []

    def add_to_history(self, text):
        timestamp = datetime.now()
        self.history.append((timestamp, text))

    def remove_from_history(self, index):
        del self.history[index]

    def get_new_clipboard_text(self):
        try:
            current_clipboard = pyperclip.paste()
        except pyperclip.PyperclipException:
            return None

        if current_clipboard and current_clipboard != self.last_clipboard:
            self.add_to_history(current_clipboard)
            self.last_clipboard = current_clipboard
            return current_clipboard

        return None

    def clear_history(self):
        self.history.clear()