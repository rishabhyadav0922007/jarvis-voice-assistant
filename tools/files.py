import subprocess
from datetime import datetime
import os
from ddgs import DDGS
import shutil
import pyautogui as pgui
from pathlib import Path
SKIP = [
    "/Library/",
    "/.venv/",
    "/node_modules/",
    "/.Trash/",
    "/site-packages/"
]

def find_file(file_name):
    out = subprocess.run([
        "mdfind",
        "-onlyin",
        os.path.expanduser("~"),
        "-name",
        file_name
    ],
        capture_output=True,
        text=True
    )

    for p in out.stdout.splitlines():
        if any(item in p for item in SKIP):
            continue
        if os.path.basename(p).lower() == file_name.lower():
            return p

    return None


def compress_pdf(file_name, quality="ebook"):

    file_name = os.path.basename(file_name)

    if not file_name.lower().endswith(".pdf"):
        return "Only PDF files are allowed"

    if quality not in ["screen", "ebook", "printer"]:
        quality = "ebook"

    if not shutil.which("gs"):
        return "Ghostscript is not installed"

    found_path = find_file(file_name)

    if not found_path:
        return "PDF not found in your home folder"

    output_path = os.path.splitext(found_path)[0] + "_compressed.pdf"

    try:
        subprocess.run([
            "gs",
            "-sDEVICE=pdfwrite",
            "-dCompatibilityLevel=1.4",
            f"-dPDFSETTINGS=/{quality}",
            "-dNOPAUSE",
            "-dQUIET",
            "-dBATCH",
            f"-sOutputFile={output_path}",
            found_path
        ], check=True)

        return f"PDF compressed successfully: {output_path}"

    except subprocess.CalledProcessError as e:
        return f"Compression failed: {e}"
