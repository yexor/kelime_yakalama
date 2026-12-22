import os
import time

import keyboard
import pyperclip


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_FILE = os.path.join(BASE_DIR, "bilmediklerim.txt")

CAPTURE_HOTKEY = "caps lock"
EXIT_HOTKEY = "esc"
MAX_LENGTH = 100
CLIPBOARD_DELAY = 0.15

saved_words = set()


def load_words():
    """Load previously saved words."""
    if os.path.exists(OUTPUT_FILE):
        with open(OUTPUT_FILE, "r", encoding="utf-8") as file:
            saved_words.update(
                line.strip().lower()
                for line in file
                if line.strip()
            )


def capture_word():
    """Capture and save the selected text."""
    pyperclip.copy("")
    keyboard.send("ctrl+c")
    time.sleep(CLIPBOARD_DELAY)

    word = pyperclip.paste().strip()

    if not word:
        print("No text selected.")
        return

    word = " ".join(word.split())

    if len(word) > MAX_LENGTH:
        print("Selection is too long. Skipped.")
        return

    if word.lower() in saved_words:
        print(f"Already saved: {word}")
        return

    with open(OUTPUT_FILE, "a", encoding="utf-8") as file:
        file.write(word + "\n")

    saved_words.add(word.lower())
    print(f"Saved: {word}")


def main():
    load_words()

    keyboard.add_hotkey(
        CAPTURE_HOTKEY,
        capture_word,
        suppress=True
    )

    print("Vocabulary Capture is ready.")
    print(f"Output file: {OUTPUT_FILE}")
    print(f"Select text and press {CAPTURE_HOTKEY.upper()}.")
    print(f"Press {EXIT_HOTKEY.upper()} to exit.")

    keyboard.wait(EXIT_HOTKEY)


if __name__ == "__main__":
    main()
