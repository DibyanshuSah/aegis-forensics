import subprocess
import os

BASE_DIR = os.getcwd()


def run_command(command):
    try:
        result = subprocess.run(command, capture_output=True, text=True, shell=True)
        return result.stdout if result.stdout else result.stderr
    except Exception as e:
        return str(e)


def run_strings(file_path):
    path = os.path.join(BASE_DIR, "strings64.exe")
    return run_command(f'"{path}" -accepteula -n 6 "{file_path}"')


def extract_indicators(strings_output):
    indicators = []
    useful = []

    keywords = ["http", "https", "cmd", "powershell", "payload", "exe"]

    for line in strings_output.split("\n"):
        clean = line.strip()

        if len(clean) > 6:
            useful.append(clean)

        for k in keywords:
            if k in clean.lower():
                indicators.append(k)

    return indicators, useful[:25]


def analyze_binary(file_path):
    strings = run_strings(file_path)

    indicators, useful = extract_indicators(strings)

    return {
        "strings": useful,
        "indicators": indicators,
        "file_type": "binary"
    }