# hard-paste

Type clipboard content as simulated keystrokes — for environments that block pasting (remote desktop, VMs, browser-based terminals, etc.).

Trigger with **Ctrl+Shift+V**. The text is typed character by character with human-like timing: variable speed, punctuation pauses, and occasional "thinking" pauses.

## Requirements

Python 3.13+ and a clipboard CLI tool:

| Session type | Install |
|---|---|
| X11 | `sudo apt-get install xclip` |
| Wayland | `sudo apt-get install wl-clipboard` |

## Usage

```bash
uv run type.py
```

Then copy any text and press **Ctrl+Shift+V** in the target window.

> The script needs to run as root (or with input device permissions) for the `keyboard` library to capture global hotkeys.

## How it works

- Reads the clipboard via `wl-paste` or `xclip`/`xsel`
- Types each character individually using `pyautogui`
- Newlines → `Enter`, tabs → `Tab`
- Randomised delays per character (40–180ms base)
- Slower after punctuation (`.!?:;,`) — 150–450ms
- ~4% chance of a longer "thinking" pause (400–1200ms) at word boundaries
