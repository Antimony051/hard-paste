# /// script
# requires-python = ">=3.13"
# dependencies = [
#     "keyboard",
#     "pyautogui",
# ]
# ///
import pyautogui
import keyboard
import subprocess
import time
import random

pyautogui.PAUSE = 0  # Disable built-in delay — we control timing manually


def get_clipboard() -> str:
    # Try Wayland first, then X11 fallbacks
    for cmd in (
        ['wl-paste', '--no-newline'],
        ['xclip', '-selection', 'clipboard', '-o'],
        ['xsel', '--clipboard', '--output'],
    ):
        try:
            return subprocess.check_output(cmd, stderr=subprocess.DEVNULL).decode()
        except (FileNotFoundError, subprocess.CalledProcessError):
            continue
    raise RuntimeError("No clipboard tool found. Install wl-clipboard (Wayland) or xclip/xsel (X11).")

SLOW_PUNCT    = frozenset('.!?:;,')
BASE_INTERVAL = (0.04, 0.18)   # Normal character delay
SPACE_DELAY   = (0.06, 0.20)   # After a space / word boundary
PUNCT_DELAY   = (0.15, 0.45)   # After sentence-ending punctuation
NEWLINE_DELAY = (0.10, 0.30)   # After pressing Enter
THINK_DELAY   = (0.40, 1.20)   # Occasional "thinking" pause
THINK_PROB    = 0.04            # Chance of a thinking pause at each space


def type_text(text: str):
    if not text:
        print("Clipboard is empty.")
        return

    print(f"Typing {len(text)} characters...")
    time.sleep(random.uniform(0.5, 0.87))  # Delay before starting

    for char in text:
        if char == '\n':
            pyautogui.press('enter')
            time.sleep(random.uniform(*NEWLINE_DELAY))
        elif char == '\t':
            pyautogui.press('tab')
            time.sleep(random.uniform(*BASE_INTERVAL))
        else:
            pyautogui.write(char, interval=0)
            if char in SLOW_PUNCT:
                time.sleep(random.uniform(*PUNCT_DELAY))
            elif char == ' ':
                if random.random() < THINK_PROB:
                    time.sleep(random.uniform(*THINK_DELAY))
                else:
                    time.sleep(random.uniform(*SPACE_DELAY))
            else:
                time.sleep(random.uniform(*BASE_INTERVAL))


print("Press Ctrl+Shift+V to trigger typing from clipboard...")

while True:
    if keyboard.is_pressed('ctrl+shift+v'):
        print("Ctrl+Shift+V pressed. Typing clipboard content...")
        type_text(get_clipboard())
        time.sleep(1)  # Cooldown to prevent re-triggering
    time.sleep(0.05)  # Prevent CPU burn
