import subprocess
from datetime import datetime
import pyautogui as pgui
from pathlib import Path
from platformdirs import user_desktop_dir

def set_volume(level):
    try:
        level = int(level)
    except ValueError:
        return "volume must be a number between 0 to 100"

    if level < 0 or level > 100:
        return "volume must be between 0 to 100"

    subprocess.run([
        "osascript",
        "-e",
        f"set volume output volume {level}"
    ])

    return f"volume set to {level}"


def take_screenshot():
    try:
        folder = Path(user_desktop_dir()) / "jarvis_screenshot"
        folder.mkdir(parents=True, exist_ok=True)
        stamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
        path = folder / f"shot_{stamp}.png"
        pgui.screenshot().save(path)
        return f"Screenshot successfully saved at {path}"
    except Exception as e:
        return f"Screenshot failed: {type(e).__name__}: {e}"
    
def get_time():
    current_time = datetime.now()
    format_time = current_time.strftime("%A, %d %B %Y, %I:%M %p")
    return format_time
