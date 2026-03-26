import subprocess
import fitz


def run_command(command):
    try:
        result = subprocess.run(command, capture_output=True, text=True, shell=True)
        return result.stdout if result.stdout else result.stderr
    except Exception as e:
        return str(e)


def run_pdfid(file_path):
    return run_command(f'python pdfid.py "{file_path}"')


def run_pdf_parser(file_path):
    raw = run_command(f'python pdf-parser.py "{file_path}"')

    # -------- CLEANING LOGIC --------
    lines = raw.split("\n")
    structured = []
    capture = False

    keywords = ["/JS", "/JavaScript", "/OpenAction", "/AA", "/Launch", "/URI"]

    for line in lines:
        line = line.strip()

        # Start capturing useful objects
        if line.startswith("obj"):
            capture = False

        for key in keywords:
            if key in line:
                capture = True

        if capture:
            structured.append(line)

    # Fallback if nothing found
    if not structured:
        structured = ["No suspicious structured objects found"]

    return "\n".join(structured[:100])


def run_pymupdf(file_path):
    try:
        doc = fitz.open(file_path)
        metadata = doc.metadata
        text = ""

        for page in doc:
            text += page.get_text()

        return {"metadata": metadata, "text_sample": text[:1000]}

    except Exception as e:
        return {"error": str(e)}


def extract_indicators(output):
    keywords = ["/JavaScript", "/OpenAction", "/AA", "/Launch", "/EmbeddedFile"]
    return [k for k in keywords if k in output]


def analyze_pdf(file_path):
    results = {}

    pdfid_output = run_pdfid(file_path)
    results["pdfid"] = pdfid_output

    indicators = extract_indicators(pdfid_output)
    results["indicators"] = indicators

    # Only run deep analysis if needed
    if indicators:
        results["pdf_parser"] = run_pdf_parser(file_path)
    else:
        results["pdf_parser"] = "Clean PDF (no suspicious objects)"

    results["pymupdf"] = run_pymupdf(file_path)

    results["file_type"] = "pdf"

    return results