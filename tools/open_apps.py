import subprocess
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

