def calculate_risk(results):
    indicators = [i.lower() for i in results.get("indicators", [])]
    file_type = results.get("file_type", "unknown")

    score = 0

    # -------- PDF --------
    if file_type == "pdf":
        if "/javascript" in indicators or "/openaction" in indicators:
            score += 2

        if "embeddedfile" in indicators:
            score += 1

        if "/javascript" in indicators and "/openaction" in indicators:
            score += 2

    # -------- IMAGE --------
    elif file_type == "image":
        if "base64" in indicators:
            score += 2

        if "http" in indicators or "https" in indicators:
            score += 1

    # -------- BINARY --------
    elif file_type == "binary":
        high_signals = ["powershell", "cmd", "payload", "shell", "wget", "curl"]

        for sig in high_signals:
            if sig in indicators:
                score += 3

        if "exe" in indicators:
            score += 1

    # -------- DOCX --------
    elif file_type == "docx":
        if "http" in indicators:
            score += 1

        if "powershell" in indicators or "cmd" in indicators:
            score += 3

    # -------- ZIP --------
    elif file_type == "zip":
        suspicious_files = ["exe", "bat", "ps1", "dll"]

        for sig in indicators:
            for sf in suspicious_files:
                if sf in sig:
                    score += 2

    # -------- FINAL --------
    if score >= 5:
        return "High"
    elif score >= 2:
        return "Medium"
    else:
        return "Low"


def generate_summary(results):
    indicators = results.get("indicators", [])
    file_type = results.get("file_type", "unknown")

    if not indicators:
        return f"No suspicious activity detected in {file_type.upper()} file."

    return f"{file_type.upper()} file contains indicators: {', '.join(indicators)}. Further validation recommended."


def analyze_results(results):
    return {
        "risk": calculate_risk(results),
        "summary": generate_summary(results)
    }