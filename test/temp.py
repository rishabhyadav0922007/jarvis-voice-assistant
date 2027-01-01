import pyautogui
from pathlib import Path
from datetime import datetime

print("Starting screenshot test...")

try:
    # Capture screenshot
    img = pyautogui.screenshot()

    print("Screenshot captured!")
    print("Image dimensions:", img.size)

    # Save to current directory
    path = Path.cwd() / f"test_{datetime.now():%Y%m%d_%H%M%S}.png"

    img.save(path)

    print("Saved location:", path.resolve())
    print("File exists:", path.exists())
    print("File size:", path.stat().st_size, "bytes")

except Exception as e:
    print("ERROR:", type(e).__name__, str(e))