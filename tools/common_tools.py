import subprocess


# -----------------------------
# Generic Command Runner
# -----------------------------
def run_command(command):
    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            shell=True
        )
        return {
            "stdout": result.stdout,
            "stderr": result.stderr,
            "returncode": result.returncode
        }
    except Exception as e:
        return {
            "stdout": "",
            "stderr": str(e),
            "returncode": -1
        }


# -----------------------------
# Clean Output Helper
# -----------------------------
def clean_output(output_dict):
    if output_dict["stdout"]:
        return output_dict["stdout"]
    return output_dict["stderr"]


# -----------------------------
# Simple Keyword Scanner
# -----------------------------
def keyword_scan(text, keywords):
    found = []

    text = text.lower()

    for keyword in keywords:
        if keyword.lower() in text:
            found.append(keyword)

    return found