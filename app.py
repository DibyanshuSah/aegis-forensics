import streamlit as st
from tools.pdf_tools import analyze_pdf
from tools.image_tools import analyze_image
from tools.binary_tools import analyze_binary
from tools.docx_tools import analyze_docx
from tools.zip_tools import analyze_zip
from ai.analyzer import analyze_results
from utils.file_handler import save_file


st.set_page_config(page_title="AegisDFIR", layout="wide")

st.title("🛡️ AegisDFIR")
st.markdown("### Digital Forensics & Incident Response Toolkit")

uploaded_file = st.file_uploader(
    "Upload File",
    type=["pdf", "jpg", "jpeg", "png", "bin", "exe", "docx", "zip"]
)

if uploaded_file:
    file_path = save_file(uploaded_file)
    st.success("File uploaded successfully")

    if st.button("Analyze"):
        with st.spinner("Performing DFIR Analysis..."):

            filename = uploaded_file.name.lower()

            # -------- FILE ROUTING --------
            if filename.endswith(".pdf"):
                results = analyze_pdf(file_path)

            elif filename.endswith((".jpg", ".jpeg", ".png")):
                results = analyze_image(file_path)

            elif filename.endswith(".docx"):
                results = analyze_docx(file_path)

            elif filename.endswith(".zip"):
                results = analyze_zip(file_path)

            else:
                results = analyze_binary(file_path)

            ai_output = analyze_results(results)

        # -------- AI VERDICT --------
        st.subheader("📊 Analysis Verdict")
        st.write(f"**Risk Level:** {ai_output['risk']}")
        st.write(f"**Summary:** {ai_output['summary']}")

        # -------- INDICATORS --------
        st.markdown("### 🚨 Indicators")
        indicators = results.get("indicators", [])

        if indicators:
            st.write(", ".join(indicators))
        else:
            st.write("No indicators detected")

        # -------- PDF --------
        if filename.endswith(".pdf"):

            if "pdfid" in results:
                st.markdown("### 🔍 PDF Structure Analysis")

                lines = results["pdfid"].split("\n")
                keywords = ["JavaScript", "OpenAction", "AA", "Launch", "EmbeddedFile", "URI"]

                for line in lines:
                    for key in keywords:
                        if key in line:
                            st.code(line.strip())

            if "pymupdf" in results and "metadata" in results["pymupdf"]:
                st.markdown("### 📑 Metadata")
                st.json(results["pymupdf"]["metadata"])

            if "pymupdf" in results and "text_sample" in results["pymupdf"]:
                st.markdown("### 📝 Text Preview")
                st.code(results["pymupdf"]["text_sample"][:500])

            if "pdf_parser" in results:
                with st.expander("🔬 Deep Analysis (Advanced)"):
                    st.code(results["pdf_parser"])

        # -------- IMAGE --------
        elif filename.endswith((".jpg", ".jpeg", ".png")):

            if "exiftool" in results:
                st.markdown("### 🧬 Image Metadata")

                for key, value in results["exiftool"].items():
                    st.markdown(
                        f"<span style='font-weight:600'>{key}</span> : "
                        f"<span style='color:#4da6ff'>{value}</span>",
                        unsafe_allow_html=True
                    )

            if "strings" in results:
                st.markdown("### 🔎 Extracted Strings")
                for s in results["strings"]:
                    st.code(s)

        # -------- DOCX --------
        elif filename.endswith(".docx"):

            st.markdown("### 📄 Extracted Document Content")
            st.code(results.get("text", ""))

        # -------- ZIP --------
        elif filename.endswith(".zip"):

            st.markdown("### 📦 ZIP Contents")
            st.json(results.get("files", []))

        # -------- BINARY --------
        else:

            st.markdown("### 🧪 Binary Analysis")

            if "strings" in results:
                st.markdown("### 🔎 Extracted Strings")
                for s in results["strings"]:
                    st.code(s)