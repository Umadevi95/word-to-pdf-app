import streamlit as st
from docx import Document
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
import io

st.title("📄 Word to PDF Converter")

uploaded_file = st.file_uploader("Upload Word file", type=['docx'])

if uploaded_file:
    st.success("File uploaded successfully!")
    
    if st.button("Convert to PDF"):
        try:
            # Read the Word document
            doc = Document(uploaded_file)
            
            # Create PDF in memory
            pdf_buffer = io.BytesIO()
            pdf_doc = SimpleDocTemplate(pdf_buffer, pagesize=letter)
            styles = getSampleStyleSheet()
            story = []
            
            # Extract text from Word and add to PDF
            for paragraph in doc.paragraphs:
                if paragraph.text.strip():
                    p = Paragraph(paragraph.text, styles['Normal'])
                    story.append(p)
                    story.append(Spacer(1, 0.2*inch))
            
            # Build PDF
            pdf_doc.build(story)
            pdf_buffer.seek(0)
            
            # Download button
            st.download_button(
                label="📥 Download PDF",
                data=pdf_buffer,
                file_name=uploaded_file.name.replace('.docx', '.pdf'),
                mime='application/pdf'
            )
            st.success("✅ Conversion successful!")
            
        except Exception as e:
            st.error(f"Error: {str(e)}")