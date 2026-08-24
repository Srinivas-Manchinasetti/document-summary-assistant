# 📄 Document Summary Assistant

A lightweight AI-powered application that accepts PDF and image documents, extracts their text, and generates smart summaries with key points, main ideas, and improvement suggestions.

## Features

- Upload PDF, PNG, JPG/JPEG, or WEBP documents
- PDF text extraction using PyMuPDF
- OCR for images and scanned PDFs using Tesseract
- Short, Medium, and Long summary modes
- AI-generated overview, key points, main ideas, and improvement suggestions
- Loading states and basic error handling
- Responsive Streamlit interface
- Download the generated summary as a text file

## Tech Stack

- **Python**
- **Streamlit** – UI and deployment
- **PyMuPDF** – PDF text extraction
- **Tesseract OCR + pytesseract** – scanned/image text extraction
- **Google Gemini API** – summary generation

## Project Structure

```text
document-summary-assistant/
├── app.py
├── requirements.txt
├── packages.txt
├── README.md
├── .gitignore
└── .streamlit/
    └── config.toml
```

## Run Locally

### 1. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 2. Install Python dependencies

```powershell
pip install -r requirements.txt
```

Install Tesseract OCR separately on Windows and ensure `tesseract.exe` is on PATH. If it is not on PATH, set the executable path in `app.py` before running.

### 3. Add your Gemini API key

PowerShell for the current terminal session:

```powershell
$env:GEMINI_API_KEY="YOUR_API_KEY"
```

Or create `.streamlit/secrets.toml`:

```toml
GEMINI_API_KEY = "YOUR_API_KEY"
```

Never commit the API key to GitHub.

### 4. Run the app

```powershell
streamlit run app.py
```

## Deployment

The project is designed for Streamlit Community Cloud. Push the repository to GitHub and deploy `app.py` from Streamlit Community Cloud. Add `GEMINI_API_KEY` in the app's Secrets settings.

## Approach

The application first validates the uploaded file and extracts text using PyMuPDF for normal PDFs. If a PDF contains little or no selectable text, its pages are rendered as images and passed through Tesseract OCR. Image uploads go directly through OCR. The extracted text is cleaned and sent to the Gemini API with a controlled prompt that requests an overview, key points, main ideas, and improvement suggestions. Users can select short, medium, or long summaries. Streamlit manages the user interface, loading states, errors, previews, and summary downloads. The architecture intentionally keeps the project small and easy to deploy while covering the core assessment requirements.

## Security Notes

- Keep API keys in environment variables or Streamlit Secrets.
- Do not commit `.streamlit/secrets.toml`.
- Uploaded files are processed in memory by the application and are not intentionally persisted by this project.
