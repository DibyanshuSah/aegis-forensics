import zipfile
import xml.etree.ElementTree as ET


def extract_docx_text(file_path):
    text = ""

    try:
        with zipfile.ZipFile(file_path) as docx:
            with docx.open("word/document.xml") as f:
                tree = ET.parse(f)
                root = tree.getroot()

                for elem in root.iter():
                    if elem.text:
                        text += elem.text + " "

        return text

    except Exception as e:
        return str(e)


def analyze_docx(file_path):
    text = extract_docx_text(file_path)

    indicators = []
    keywords = ["http", "https", "cmd", "powershell", "exe"]

    for k in keywords:
        if k in text.lower():
            indicators.append(k)

    return {
        "text": text[:1000],
        "indicators": indicators,
        "file_type": "docx"
    }