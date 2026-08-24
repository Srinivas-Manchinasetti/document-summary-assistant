# 📄 Document Summary Assistant

An AI-powered document summarization application that allows users to upload PDF and image documents, extract their text using PDF parsing or OCR, and generate clear, structured summaries using Google Gemini AI.

🔗 **Live Demo:** https://document-summary-assistant-pqhgc4uzfk2c9guovdo4hp.streamlit.app/

🔗 **GitHub:** https://github.com/Srinivas-Manchinasetti/document-summary-assistant

---

## 🚀 Overview

The Document Summary Assistant simplifies the process of understanding lengthy documents.

Users can upload a PDF or image document, extract its content automatically, and generate an AI-powered summary based on their preferred summary length.

### Key Features

* 📄 PDF and image document upload
* 🔍 PDF text extraction using PyMuPDF
* 👁️ OCR for images and scanned PDFs using Tesseract
* 🤖 AI-powered summarization using Google Gemini
* 📝 Short, Medium, and Long summary modes
* 🎯 Key points and main ideas
* 💡 Improvement suggestions
* ⬇️ Downloadable summaries
* ⚠️ Basic error handling
* ⏳ Loading states
* 📱 Simple and responsive user interface

---

## ✨ Features

### 1. 📤 Document Upload

The application supports:

* PDF
* PNG
* JPG/JPEG
* WEBP

Users can upload documents using the file picker or drag-and-drop interface.

---

### 2. 🔍 Intelligent Text Extraction

The application uses different extraction methods depending on the document type.

#### Normal PDF

Text is extracted using **PyMuPDF**.

#### Scanned PDF

If a PDF contains little or no selectable text, its pages are converted into images and processed using **Tesseract OCR**.

#### Image Documents

Images are processed directly using OCR.

This allows the application to handle both digital and scanned documents.

---

### 3. 🤖 AI-Powered Summarization

Extracted text is sent to the **Google Gemini API** for summarization.

The generated response contains:

* Overview
* Key Points
* Main Ideas
* Improvement Suggestions

---

### 4. 📝 Summary Length Selection

Users can choose between three summary lengths:

| Mode   | Description                                               |
| ------ | --------------------------------------------------------- |
| Short  | Concise summary containing the most important information |
| Medium | Balanced summary containing important details             |
| Long   | More detailed explanation of the document                 |

---

### 5. ⬇️ Download Summary

Generated summaries can be downloaded as a text file for later use.

---

## 🧠 Technical Approach

The application follows a document-processing pipeline.

### Step 1 — Upload

The user uploads a supported PDF or image document.

### Step 2 — Validation

The application validates:

* File type
* File size
* Document content

### Step 3 — Text Extraction

For PDFs, the application first attempts normal text extraction using PyMuPDF.

If insufficient text is detected, the PDF pages are rendered as images and processed using Tesseract OCR.

Image files are processed directly through OCR.

### Step 4 — Text Processing

The extracted text is cleaned and prepared before being sent to the AI model.

### Step 5 — AI Summarization

Google Gemini receives the extracted document text along with instructions based on the selected summary length.

### Step 6 — Structured Response

The AI response is organized into:

* Overview
* Key Points
* Main Ideas
* Improvement Suggestions

### Step 7 — Download

The generated summary can be downloaded as a text file.

---

## 🏗️ Application Workflow

```text
                ┌───────────────────┐
                │   Upload Document │
                │  PDF / Image File │
                └─────────┬─────────┘
                          │
                          ▼
                ┌───────────────────┐
                │  File Validation  │
                └─────────┬─────────┘
                          │
                          ▼
                ┌───────────────────┐
                │  Text Extraction  │
                └─────────┬─────────┘
                          │
                 ┌────────┴────────┐
                 │                 │
                 ▼                 ▼
          ┌─────────────┐    ┌─────────────┐
          │ PDF Parsing │    │    OCR      │
          │  PyMuPDF    │    │ Tesseract   │
          └──────┬──────┘    └──────┬──────┘
                 │                  │
                 └────────┬─────────┘
                          │
                          ▼
                ┌───────────────────┐
                │  Extracted Text   │
                └─────────┬─────────┘
                          │
                          ▼
                ┌───────────────────┐
                │  Google Gemini AI │
                │   Summarization   │
                └─────────┬─────────┘
                          │
                          ▼
                ┌───────────────────┐
                │ Structured Output │
                │                   │
                │ • Overview        │
                │ • Key Points      │
                │ • Main Ideas      │
                │ • Suggestions     │
                └─────────┬─────────┘
                          │
                          ▼
                ┌───────────────────┐
                │ Download Summary  │
                └───────────────────┘
```

---

## 🛠️ Tech Stack

| Technology        | Purpose                         |
| ----------------- | ------------------------------- |
| Python            | Application development         |
| Streamlit         | Web interface and deployment    |
| PyMuPDF           | PDF text extraction             |
| Tesseract OCR     | OCR for images and scanned PDFs |
| pytesseract       | Python interface for Tesseract  |
| Google Gemini API | AI-powered summarization        |
| Pillow            | Image processing                |

---

## 📁 Project Structure

```text
document-summary-assistant/
│
├── app.py
├── requirements.txt
├── packages.txt
├── README.md
├── .gitignore
│
└── .streamlit/
    └── config.toml
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/Srinivas-Manchinasetti/document-summary-assistant.git
cd document-summary-assistant
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install Python dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Tesseract OCR

Install Tesseract OCR separately on Windows.

The application automatically checks common Windows installation paths.

If Tesseract is installed in another location, its executable path can be configured in `app.py`.

### 5. Configure Gemini API Key

For local development, set the Gemini API key as an environment variable:

```powershell
$env:GEMINI_API_KEY="YOUR_API_KEY"
```

For Streamlit Community Cloud, configure the key through **Streamlit Secrets**.

> ⚠️ Never commit your API key to GitHub.

### 6. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

---

## ☁️ Deployment

The application is deployed using **Streamlit Community Cloud**.

### Deployment Workflow

```text
GitHub Repository
       │
       ▼
Streamlit Community Cloud
       │
       ▼
Install Dependencies
       │
       ▼
Configure GEMINI_API_KEY
       │
       ▼
Run app.py
       │
       ▼
Live Web Application
```

### Live Application

🔗 https://document-summary-assistant-pqhgc4uzfk2c9guovdo4hp.streamlit.app/

---

## 🧪 Testing

The application was tested end-to-end using the following workflow:

* ✅ PDF upload
* ✅ Image upload
* ✅ PDF text extraction
* ✅ OCR processing
* ✅ Gemini API integration
* ✅ AI summary generation
* ✅ Short summary mode
* ✅ Medium summary mode
* ✅ Long summary mode
* ✅ Key points generation
* ✅ Main ideas generation
* ✅ Improvement suggestions
* ✅ Error handling
* ✅ Loading states
* ✅ Local application testing
* ✅ Streamlit Cloud deployment
* ✅ Production application testing

---

## 🔐 Security

The application follows basic security practices:

* API keys are stored using environment variables or Streamlit Secrets.
* API keys are not stored in the source code.
* Local secrets are excluded from Git.
* Uploaded documents are processed by the application and are not intentionally persisted.

> Never share or commit your Gemini API key.

---

## ⚠️ Limitations

* The application depends on the availability of the Gemini API.
* OCR accuracy depends on the quality and resolution of scanned documents.
* Very large documents may require additional text chunking for optimal summarization.
* Complex PDF layouts such as highly structured tables may not extract perfectly.
* The current application is designed as a lightweight document summarization assistant rather than a full document management system.

---

## 🔮 Future Improvements

Possible future enhancements include:

* 📚 Multi-document summarization
* 💬 Chat with uploaded documents
* 🔎 Semantic search over document content
* 📑 Improved table extraction
* 🧠 RAG-based document question answering
* 🌐 Multi-language OCR and summarization
* 📊 Document analytics
* 👤 User authentication
* ☁️ Persistent document storage
* 📈 Usage monitoring and analytics

---

## 🎯 Project Objective

The primary objective of this project is to demonstrate the practical implementation of an AI-powered document processing pipeline combining:

**Document Upload → Text Extraction → OCR → AI Processing → Structured Summarization**

The project focuses on clean implementation, usability, error handling, and deployment of a functional AI application.

---

## 👨‍💻 Author

**Srinivas Manchinasetti**

GitHub:
https://github.com/Srinivas-Manchinasetti

---

## 📜 License

This project is intended for educational and demonstration purposes.
