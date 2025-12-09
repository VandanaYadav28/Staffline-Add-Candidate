"""
Create a resume template in Word format from the PDF
Note: You'll need to manually convert the PDF to DOCX first using:
1. Open 4406_3994104_Resume_1119202552114.pdf in Word
2. Save as 4406_3994104_Resume_Template.docx
3. Run this script will then be able to modify it

For now, creating a basic template structure
"""
from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

# Create a new Document
doc = Document()

# Add title
title = doc.add_heading('Robert Smith', 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

# Add contact information
contact = doc.add_paragraph()
contact.alignment = WD_ALIGN_PARAGRAPH.CENTER
contact.add_run('Phone: 9482107876 | Email: smith1k8996@gmail.com\n')
contact.add_run('Location: United States')

# Add Professional Summary
doc.add_heading('Professional Summary', 1)
doc.add_paragraph(
    'Experienced software professional with expertise in application development, '
    'testing, and deployment. Proven track record in delivering quality solutions.'
)

# Add Experience
doc.add_heading('Professional Experience', 1)
exp = doc.add_paragraph()
exp.add_run('Senior Software Engineer\n').bold = True
exp.add_run('Tech Company | 2020 - Present\n')
exp.add_run('• Led development of enterprise applications\n')
exp.add_run('• Collaborated with cross-functional teams\n')
exp.add_run('• Implemented best practices and coding standards')

# Add Education
doc.add_heading('Education', 1)
edu = doc.add_paragraph()
edu.add_run('Bachelor of Science in Computer Science\n').bold = True
edu.add_run('University Name | 2016 - 2020')

# Add Skills
doc.add_heading('Technical Skills', 1)
doc.add_paragraph('• Programming: Python, Java, JavaScript, C#')
doc.add_paragraph('• Frameworks: React, Angular, .NET, Django')
doc.add_paragraph('• Tools: Git, Jenkins, Docker, Kubernetes')
doc.add_paragraph('• Databases: SQL Server, MySQL, MongoDB')

# Save the document
template_path = r"C:\Users\13407\Downloads\4406_3994104_Resume_Template.docx"
doc.save(template_path)
print(f"✅ Template created: {template_path}")
print("\nIMPORTANT: Please replace this template with actual resume content from the PDF")
print("1. Open the PDF: 4406_3994104_Resume_1119202552114.pdf in Microsoft Word")
print("2. Save it as: 4406_3994104_Resume_Template.docx")
print("3. Then run the main script")
