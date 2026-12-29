import subprocess
from datetime import datetime
import os
from ddgs import DDGS
import shutil

SKIP = [
    "/Library/",
    "/.venv/",
    "/node_modules/",
    "/.Trash/",
    "/site-packages/"
]


def open_app(name):
    try:
        result = subprocess.run(
            ["open", "-a", name],
            capture_output=True,
            text=True
        )

        if result.returncode == 0:
            return f"opened: {name}"
        else:
            return f"app not found: {name}"
    except Exception as e:
        return str(e)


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
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = os.path.join(os.path.expanduser("~/Desktop"), f"shot_{stamp}.png")

    subprocess.run([
        "screencapture",
        path,
    ], check=True)

    return f"Screenshot saved at {path}"


def get_time():
    current_time = datetime.now()
    format_time = current_time.strftime("%A, %d %B %Y, %I:%M %p")
    return format_time


def web_search(query):
    if not query.strip():
        return "Empty search query"

    try:
        result = DDGS().text(query, max_results=3)

        if not result:
            return "No result found"

        lines = []

        for r in result:
            lines.append(f"Title: {r['title']}\nBody: {r['body']}")

        return "\n\n".join(lines)

    except Exception as e:
        return f"Search error: {e}"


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


def search_files(query):
    if not query.strip():
        return "Empty string"

    try:
        out = subprocess.run([
            "mdfind",
            "-onlyin",
            os.path.expanduser("~"),
            "-name",
            query
        ],
            capture_output=True,
            text=True
        )

        path = out.stdout.splitlines()

        clean = []

        for p in path:
            if not any(item in p for item in SKIP):
                clean.append(p)

        clean = clean[:5]

        if not clean:
            return f"No file found for {query}"

        return "\n".join(clean)

    except Exception as e:
        return f"Search failed: {e}"