import zipfile


def analyze_zip(file_path):
    try:
        with zipfile.ZipFile(file_path, 'r') as z:
            files = z.namelist()

        indicators = []
        keywords = ["exe", "bat", "cmd", "ps1", "dll"]

        for f in files:
            for k in keywords:
                if k in f.lower():
                    indicators.append(f)

        return {
            "files": files,
            "indicators": indicators,
            "file_type": "zip"
        }

    except Exception as e:
        return {"error": str(e), "file_type": "zip"}