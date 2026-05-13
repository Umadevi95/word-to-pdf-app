import streamlit as st
from docx2pdf import convert
import os

st.title("📄 Word to PDF Converter")

uploaded_file = st.file_uploader("Upload Word file", type=["docx"])

if uploaded_file is not None:
    # Save uploaded file
    with open("input.docx", "wb") as f:
        f.write(uploaded_file.getbuffer())

    st.success("File uploaded successfully!")

    if st.button("Convert to PDF"):
        try:
            convert("input.docx", "output.pdf")
            
            with open("output.pdf", "rb") as pdf_file:
                st.download_button(
                    label="📥 Download PDF",
                    data=pdf_file,
                    file_name="converted.pdf",
                    mime="application/pdf"
                )
        except Exception as e:
            st.error(f"Error: {e}")