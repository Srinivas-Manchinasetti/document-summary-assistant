import io
import os
import re
import shutil
from typing import List, Tuple

import fitz  # PyMuPDF
import pytesseract
import streamlit as st
from PIL import Image
from google import genai
from google.genai import types

st.set_page_config(
    page_title="Document Summary Assistant",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------- Styling ----------
st.markdown(
    """
    <style>
    .main-title {font-size: 2.6rem; font-weight: 800; margin-bottom: 0.2rem;}
    .subtitle {font-size: 1.05rem; color: #667085; margin-bottom: 1.5rem;}
    .metric-card {padding: 1rem; border: 1px solid #e4e7ec; border-radius: 14px; background: #fafafa;}
    .summary-box {padding: 1.2rem; border: 1px solid #d0d5dd; border-radius: 14px; background: #ffffff; line-height: 1.65;}
    .small-note {color: #667085; font-size: 0.88rem;}
    </style>
    """,
    unsafe_allow_html=True,
)

MAX_FILE_SIZE_MB = 20
ALLOWED_TYPES = ["pdf", "png", "jpg", "jpeg", "webp"]


def extract_pdf_text(file_bytes: bytes) -> Tuple[str, int]:
    """Extract selectable text from a PDF while preserving page boundaries."""
    doc = fitz.open(stream=file_bytes, filetype="pdf")
    pages = []
    for page_no, page in enumerate(doc, start=1):
        text = page.get_text("text", sort=True).strip()
        if text:
            pages.append(f"--- Page {page_no} ---\n{text}")
    return "\n\n".join(pages), len(doc)


def configure_tesseract() -> None:
    """Find Tesseract automatically on Windows/Linux deployment environments."""
    if shutil.which("tesseract"):
        return
    common_windows_paths = [
        r"C:\Program Files\Tesseract-OCR\tesseract.exe",
        r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe",
    ]
    for path in common_windows_paths:
        if os.path.exists(path):
            pytesseract.pytesseract.tesseract_cmd = path
            return


configure_tesseract()


def ocr_image(file_bytes: bytes) -> str:
    """Extract text from an image using Tesseract OCR."""
    image = Image.open(io.BytesIO(file_bytes))
    return pytesseract.image_to_string(image).strip()


def ocr_pdf_scanned(file_bytes: bytes) -> Tuple[str, int]:
    """OCR PDF pages that do not contain selectable text."""
    doc = fitz.open(stream=file_bytes, filetype="pdf")
    pages = []
    for page_no, page in enumerate(doc, start=1):
        pix = page.get_pixmap(matrix=fitz.Matrix(1.5, 1.5), alpha=False)
        image = Image.open(io.BytesIO(pix.tobytes("png")))
        text = pytesseract.image_to_string(image).strip()
        if text:
            pages.append(f"--- Page {page_no} (OCR) ---\n{text}")
    return "\n\n".join(pages), len(doc)


def clean_text(text: str) -> str:
    text = re.sub(r"\n{3,}", "\n\n", text)
    text = re.sub(r"[ \t]{2,}", " ", text)
    return text.strip()


def build_prompt(text: str, length: str) -> str:
    length_guidance = {
        "Short": "Keep the summary concise: about 5-7 bullet points and a short overview paragraph.",
        "Medium": "Give a balanced summary: about 8-12 bullet points plus a clear overview.",
        "Long": "Give a detailed summary: about 12-18 bullet points, preserving important context and relationships.",
    }[length]

    # Keep enough context for useful summaries while avoiding excessive requests.
    max_chars = 100000
    source = text[:max_chars]

    return f"""
You are a document analysis assistant. Summarize ONLY the source document below.
Do not invent facts. If something is unclear or missing, say so.

Summary length: {length}.
{length_guidance}

Return exactly these sections:
1. Overview
2. Key Points
3. Main Ideas
4. Improvement Suggestions

For Improvement Suggestions, provide practical suggestions for making the document clearer,
more concise, better organized, or more actionable. If the document is already strong,
say that and give only relevant suggestions.

SOURCE DOCUMENT:
{source}
"""


def generate_summary(text: str, length: str, api_key: str) -> str:
    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=build_prompt(text, length),
        config=types.GenerateContentConfig(
            temperature=0.2,
            max_output_tokens=5000,
        ),
    )
    if not response.text:
        raise RuntimeError("The AI service returned an empty response.")
    return response.text.strip()


def split_sections(summary: str) -> dict:
    """Turn the model's four requested sections into displayable blocks."""
    headings = ["Overview", "Key Points", "Main Ideas", "Improvement Suggestions"]
    result = {h: "" for h in headings}
    current = None
    for raw_line in summary.splitlines():
        line = raw_line.strip()
        normalized = re.sub(r"^\d+\.\s*", "", line).rstrip(":").strip()
        matched = next((h for h in headings if normalized.lower() == h.lower()), None)
        if matched:
            current = matched
            continue
        if current and line:
            result[current] += ("\n" if result[current] else "") + line
    if not any(result.values()):
        result["Overview"] = summary
    return result


def render_summary(summary: str) -> None:
    sections = split_sections(summary)
    for heading in ["Overview", "Key Points", "Main Ideas", "Improvement Suggestions"]:
        content = sections[heading]
        if not content:
            continue
        st.subheader(heading)
        st.markdown(f'<div class="summary-box">{content.replace(chr(10), "<br>")}</div>', unsafe_allow_html=True)


# ---------- App ----------
st.markdown('<div class="main-title">📄 Document Summary Assistant</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="subtitle">Upload a PDF or image and turn it into a clear, actionable summary.</div>',
    unsafe_allow_html=True,
)

with st.sidebar:
    st.header("⚙️ Summary Settings")
    summary_length = st.radio("Summary length", ["Short", "Medium", "Long"], index=1)
    st.divider()
    st.markdown("**Supported files**")
    st.caption("PDF, PNG, JPG/JPEG, WEBP")
    st.caption(f"Maximum size: {MAX_FILE_SIZE_MB} MB")
    st.divider()
    st.markdown("**Pipeline**")
    st.caption("Upload → Extract/OCR → AI Summary → Key Points")

try:
    api_key = st.secrets["GEMINI_API_KEY"]
except Exception:
    api_key = os.getenv("GEMINI_API_KEY", "")

uploaded = st.file_uploader(
    "Drop your document here or click Browse",
    type=ALLOWED_TYPES,
    accept_multiple_files=False,
    help="Upload a text PDF, scanned PDF, or image document.",
)

if uploaded is None:
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown('<div class="metric-card"><b>📥 Upload</b><br><span class="small-note">PDF or image documents</span></div>', unsafe_allow_html=True)
    with col2:
        st.markdown('<div class="metric-card"><b>🔍 Extract</b><br><span class="small-note">PDF parsing or OCR</span></div>', unsafe_allow_html=True)
    with col3:
        st.markdown('<div class="metric-card"><b>🤖 Summarize</b><br><span class="small-note">AI overview and key ideas</span></div>', unsafe_allow_html=True)
    st.info("Upload a document to begin.")
    st.stop()

if uploaded.size > MAX_FILE_SIZE_MB * 1024 * 1024:
    st.error(f"File is too large. Please upload a file smaller than {MAX_FILE_SIZE_MB} MB.")
    st.stop()

file_bytes = uploaded.getvalue()
ext = uploaded.name.lower().rsplit(".", 1)[-1]

col_a, col_b, col_c = st.columns(3)
with col_a:
    st.metric("File", uploaded.name[:25])
with col_b:
    st.metric("Size", f"{uploaded.size / 1024:.1f} KB")
with col_c:
    st.metric("Type", ext.upper())

with st.expander("👀 Preview uploaded document"):
    if ext in {"png", "jpg", "jpeg", "webp"}:
        st.image(file_bytes, use_container_width=True)
    else:
        st.caption("PDF preview is available through the extracted text below.")

if st.button("🔎 Extract Text", use_container_width=True):
    try:
        with st.spinner("Extracting text…"):
            if ext == "pdf":
                text, page_count = extract_pdf_text(file_bytes)
                extraction_method = "PDF text parsing"
                if len(text.strip()) < 50:
                    text, page_count = ocr_pdf_scanned(file_bytes)
                    extraction_method = "OCR (scanned PDF)"
            else:
                text = ocr_image(file_bytes)
                page_count = 1
                extraction_method = "Tesseract OCR"

            text = clean_text(text)
            if not text:
                raise ValueError("No readable text was detected in the document.")

            st.session_state.extracted_text = text
            st.session_state.page_count = page_count
            st.session_state.extraction_method = extraction_method
            st.session_state.summary = None
    except Exception as exc:
        st.error(f"Text extraction failed: {exc}")

if "extracted_text" in st.session_state:
    st.success(
        f"Extracted text successfully using {st.session_state.extraction_method}. "
        f"Pages: {st.session_state.page_count}."
    )

    with st.expander("📃 View extracted text"):
        st.text_area("Extracted content", st.session_state.extracted_text, height=300, label_visibility="collapsed")

    if not api_key:
        st.warning("Add your Gemini API key as GEMINI_API_KEY to enable AI summaries.")
    else:
        if st.button("✨ Generate Smart Summary", type="primary", use_container_width=True):
            try:
                with st.spinner(f"Generating {summary_length.lower()} summary…"):
                    st.session_state.summary = generate_summary(
                        st.session_state.extracted_text,
                        summary_length,
                        api_key,
                    )
            except Exception as exc:
                st.error(f"Summary generation failed: {exc}")

if st.session_state.get("summary"):
    st.divider()
    st.subheader(f"📝 {summary_length} Summary")
    render_summary(st.session_state.summary)

    st.download_button(
        "⬇️ Download Summary",
        data=st.session_state.summary,
        file_name="document_summary.txt",
        mime="text/plain",
        use_container_width=True,
    )
