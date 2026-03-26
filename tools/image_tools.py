import subprocess
import os

BASE_DIR = os.getcwd()


def run_command(command):
    try:
        result = subprocess.run(command, capture_output=True, text=True, shell=True)
        return result.stdout if result.stdout else result.stderr
    except Exception as e:
        return str(e)


def run_exiftool(file_path):
    path = os.path.join(BASE_DIR, "exiftool", "exiftool.exe")
    raw = run_command(f'"{path}" "{file_path}"')

    # -------- CLEAN PARSE --------
    metadata = {}

    for line in raw.split("\n"):
        if ":" in line:
            parts = line.split(":", 1)
            key = parts[0].strip()
            value = parts[1].strip()
            metadata[key] = value

    return metadata


def run_strings(file_path):
    path = os.path.join(BASE_DIR, "strings64.exe")
    return run_command(f'"{path}" -accepteula -n 6 "{file_path}"')


def extract_indicators(exif_output, strings_output):
    indicators = []
    useful = []

    keywords = ["http", "https", "cmd", "powershell", "base64", "exe"]

    for line in strings_output.split("\n"):
        clean = line.strip()

        if len(clean) > 6:
            useful.append(clean)

        for k in keywords:
            if k in clean.lower():
                indicators.append(k)

    return indicators, useful[:20]


def analyze_image(file_path):
    exif = run_exiftool(file_path)
    strings = run_strings(file_path)

    indicators, useful = extract_indicators(exif, strings)

    return {
        "exiftool": exif,  # now structured dict
        "strings": useful,
        "indicators": indicators,
        "file_type": "image"
    }