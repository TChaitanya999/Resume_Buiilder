from flask import Flask, render_template, request, jsonify, send_file
from fpdf import FPDF
import os
import webbrowser
from threading import Timer
import io

app = Flask(__name__)

# Resume data storage
resume_data = {
    "contact_info": {},
    "experience": [],
    "education": [],
    "skills": [],
    "projects": [],
    "certifications": [],
    "achievements": []
}

def open_browser():
    """Open browser after a short delay"""
    webbrowser.open('http://127.0.0.1:5000')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/resume', methods=['GET', 'POST'])
def handle_resume():
    global resume_data
    if request.method == 'POST':
        resume_data = request.json
        return jsonify({"status": "success"})
    return jsonify(resume_data)

@app.route('/api/add-experience', methods=['POST'])
def add_experience():
    data = request.json
    resume_data["experience"].append(data)
    return jsonify({"status": "success"})

@app.route('/api/add-education', methods=['POST'])
def add_education():
    data = request.json
    resume_data["education"].append(data)
    return jsonify({"status": "success"})

@app.route('/api/add-skill', methods=['POST'])
def add_skill():
    data = request.json
    resume_data["skills"].append(data)
    return jsonify({"status": "success"})

@app.route('/api/add-project', methods=['POST'])
def add_project():
    data = request.json
    resume_data["projects"].append(data)
    return jsonify({"status": "success"})

@app.route('/api/add-certification', methods=['POST'])
def add_certification():
    data = request.json
    resume_data["certifications"].append(data)
    return jsonify({"status": "success"})

@app.route('/api/add-achievement', methods=['POST'])
def add_achievement():
    data = request.json
    resume_data["achievements"].append(data)
    return jsonify({"status": "success"})

@app.route('/api/remove-item/<item_type>/<int:index>', methods=['DELETE'])
def remove_item(item_type, index):
    if item_type in resume_data and index < len(resume_data[item_type]):
        resume_data[item_type].pop(index)
        return jsonify({"status": "success"})
    return jsonify({"status": "error"}), 400

@app.route('/generate-pdf', methods=['POST'])
def generate_pdf():
    global resume_data
    resume_data = request.json
    
    pdf = FPDF()
    pdf.add_page()
    
    # Contact Information
    contact = resume_data["contact_info"]
    pdf.set_font('Arial', 'B', 18)
    pdf.cell(0, 10, contact.get('name', 'Resume'), 0, 1, 'C')
    
    pdf.set_font('Arial', '', 10)
    contact_text = f"{contact.get('email', '')} | {contact.get('phone', '')} | {contact.get('address', '')}"
    pdf.multi_cell(0, 5, contact_text)
    
    if contact.get('linkedin'):
        pdf.cell(0, 5, f"LinkedIn: {contact.get('linkedin', '')}", 0, 1)
    if contact.get('github'):
        pdf.cell(0, 5, f"GitHub: {contact.get('github', '')}", 0, 1)
    
    pdf.ln(5)
    
    # Work Experience
    if resume_data["experience"]:
        pdf.set_font('Arial', 'B', 12)
        pdf.cell(0, 10, "Experience", 0, 1)
        pdf.set_font('Arial', '', 10)
        
        for exp in resume_data["experience"]:
            pdf.set_font('Arial', 'B', 11)
            pdf.cell(0, 8, f"{exp.get('title', '')} at {exp.get('company', '')}", 0, 1)
            pdf.set_font('Arial', '', 10)
            pdf.cell(0, 6, f"{exp.get('start_date', '')} - {exp.get('end_date', '')}", 0, 1)
            if exp.get('details'):
                pdf.multi_cell(0, 5, exp.get('details', ''))
            pdf.ln(3)
    
    # Education
    if resume_data["education"]:
        pdf.set_font('Arial', 'B', 12)
        pdf.cell(0, 10, "Education", 0, 1)
        pdf.set_font('Arial', '', 10)
        
        for edu in resume_data["education"]:
            pdf.set_font('Arial', 'B', 11)
            pdf.cell(0, 8, f"{edu.get('degree', '')}", 0, 1)
            pdf.set_font('Arial', '', 10)
            pdf.cell(0, 6, f"{edu.get('institution', '')} | {edu.get('start_year', '')} - {edu.get('end_year', '')}", 0, 1)
            pdf.ln(3)
    
    # Skills
    if resume_data["skills"]:
        pdf.set_font('Arial', 'B', 12)
        pdf.cell(0, 10, "Skills", 0, 1)
        pdf.set_font('Arial', '', 10)
        skills_text = ', '.join(resume_data["skills"])
        pdf.multi_cell(0, 5, skills_text)
        pdf.ln(3)
    
    # Projects
    if resume_data["projects"]:
        pdf.set_font('Arial', 'B', 12)
        pdf.cell(0, 10, "Projects", 0, 1)
        pdf.set_font('Arial', '', 10)
        
        for proj in resume_data["projects"]:
            pdf.set_font('Arial', 'B', 11)
            pdf.cell(0, 8, proj.get('name', ''), 0, 1)
            pdf.set_font('Arial', '', 10)
            if proj.get('description'):
                pdf.multi_cell(0, 5, proj.get('description', ''))
            if proj.get('technologies'):
                pdf.cell(0, 5, f"Technologies: {proj.get('technologies', '')}", 0, 1)
            pdf.ln(3)
    
    # Certifications
    if resume_data["certifications"]:
        pdf.set_font('Arial', 'B', 12)
        pdf.cell(0, 10, "Certifications", 0, 1)
        pdf.set_font('Arial', '', 10)
        
        for cert in resume_data["certifications"]:
            pdf.cell(0, 8, f"{cert.get('name', '')} by {cert.get('provider', '')} ({cert.get('year', '')})", 0, 1)
    
    # Achievements
    if resume_data["achievements"]:
        pdf.set_font('Arial', 'B', 12)
        pdf.cell(0, 10, "Achievements", 0, 1)
        pdf.set_font('Arial', '', 10)
        
        for ach in resume_data["achievements"]:
            pdf.cell(0, 8, f"• {ach}", 0, 1)
    
    # Save to bytes correctly and return
    # Use FPDF.output(dest='S') to get the PDF content as a string/bytes,
    # then encode to latin-1 and wrap in BytesIO for send_file.
    pdf_data = pdf.output(dest='S')
    # output(dest='S') may return a str in some environments; ensure bytes
    if isinstance(pdf_data, str):
        pdf_bytes = io.BytesIO(pdf_data.encode('latin-1'))
    else:
        pdf_bytes = io.BytesIO(pdf_data)
    pdf_bytes.seek(0)

    return send_file(pdf_bytes, mimetype='application/pdf', as_attachment=True, download_name='generated_resume.pdf')

if __name__ == "__main__":
    # Open browser after 1 second
    timer = Timer(1, open_browser)
    timer.daemon = True
    timer.start()
    
    app.run(debug=False, port=5000)