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

## PDF Corruption / Unable to Open (Troubleshooting)

If your downloaded PDF reports "We can't open this file" or similar (as in the provided screenshot), the cause is usually an invalid/partially-corrupted bytes stream sent by the server. I updated `resumeBuilder.py` to correctly produce PDF bytes using:

- `pdf.output(dest='S')` to obtain the PDF as a string, then encoded to bytes and wrapped in `io.BytesIO` for `send_file`.

If you still get a corrupted PDF, try the following checks:

1. Reinstall dependencies and restart the app:

```bash
pip install -r requirements.txt --upgrade
python resumeBuilder.py
```

2. Generate a small sample PDF to validate the FPDF library (run a short snippet):

```python
from fpdf import FPDF
pdf = FPDF()
pdf.add_page()
pdf.set_font('Arial','B',16)
pdf.cell(40,10,'Hello World!')
pdf.output('test.pdf')
```

Open `test.pdf`. If `test.pdf` opens but the app download doesn't, the issue is in the HTTP response handling or the client browser. If `test.pdf` also fails, reinstall `fpdf`.

3. Try a different PDF reader (Adobe Acrobat, SumatraPDF, or your browser PDF viewer). Some readers are more permissive than others.

4. Check the downloaded file size — zero bytes or very small files indicate server-side failure. Confirm the Flask server logs for exceptions when generating the PDF.

## Notes about the current implementation

- The UI persists items in `localStorage` while you edit. The `Generate PDF` button sends the full resume JSON to the `/generate-pdf` endpoint which returns a PDF stream.
- The PDF generation uses `FPDF` to layout content. The server returns the PDF using Flask's `send_file` with correct MIME type.
- Template: `templates/index.html` contains the front-end app (vanilla JS) and should be editable to change UI or layout.

## Next steps / Improvements

- Add server-side validation of incoming JSON before PDF creation.
- Add an HTML-to-PDF renderer (WeasyPrint or wkhtmltopdf) for more design control.
- Add option to preview HTML resume in the browser before downloading PDF.

## Support

If you still have trouble opening generated PDFs after the fix, please provide:

- The downloaded PDF file size (in bytes)
- The exact error message and the PDF reader used (e.g., Acrobat Reader, Edge built-in viewer)
- Any server-side traceback from the console when you clicked "Download PDF"

I'll use that information to reproduce and fix the issue further.

---

Created/updated by the project helper to include web UI and PDF handling fixes.
