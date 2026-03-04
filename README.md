# Resume Builder (Web)

A simple web-based Resume Builder that lets you enter contact information, experience, education, skills, projects, certifications and achievements in your browser and download a generated PDF.

This project uses Flask for the web UI and FPDF for PDF generation. The browser UI stores entries in localStorage while you work and sends the full resume to the server when you request a PDF.

---

## Files

- `resumeBuilder.py` - Main Flask application and PDF generation endpoint.
- `templates/index.html` - Single-page form UI used by the app.
- `requirements.txt` - Python dependencies (Flask, fpdf).
- `generated_resume.pdf` - (created at runtime when generating from the original CLI version). The web version returns a download stream.

## Requirements

- Python 3.8+ (recommended)
- pip

## Install

From the project folder, create a virtualenv (optional) and install dependencies:

```bash
python -m venv .venv
.\venv\Scripts\activate  # Windows
# or on macOS / Linux: source .venv/bin/activate

pip install -r requirements.txt
```

## Run

Start the Flask app (this will open your browser automatically):

```bash
python resumeBuilder.py
```

Then the browser should open at: `http://127.0.0.1:5000`.

Fill in the form, add experience/education/projects/etc., then click "📥 Download PDF" to request a PDF from the server. The file will be streamed for download.


