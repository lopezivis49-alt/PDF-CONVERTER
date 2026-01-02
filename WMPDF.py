import streamlit as st
from pdf2docx import Converter
import pdfplumber
from docx import Document
import io
import pytesseract
from PIL import Image

st.set_page_config(page_title="PDF to Word", layout="wide")
st.title("🔄 PDF → Word Converter Pro")
st.markdown("**Gratis • OCR • Todas las páginas • Preview**")

# Sidebar info
st.sidebar.markdown("### 📱 Móvil OK")
st.sidebar.markdown("- Sube PDF")
st.sidebar.markdown("- Preview")
st.sidebar.markdown("- Descarga Word")

# Upload PDF
uploaded_file = st.file_uploader("📤 Sube tu PDF", type="pdf")

if uploaded_file is not None:
    # Guardar temporal
    with open("temp.pdf", "wb") as f:
        f.write(uploaded_file.getvalue())
    
    # Preview primera página
    with pdfplumber.open("temp.pdf") as pdf:
        if pdf.pages:
            img = pdf.pages[0].to_image(resolution=100).original
            st.image(img, caption="Preview página 1", use_column_width=True)
    
    # Botones
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("🚀 Convertir TODAS las páginas", type="primary"):
            with st.spinner("Convirtiendo..."):
                cv = Converter("temp.pdf")
                cv.convert("output.docx")
                cv.close()
            
            # Descarga
            with open("output.docx", "rb") as f:
                st.download_button(
                    "📥 Descargar Word",
                    f.read(),
                    "documento_convertido.docx",
                    "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
                )
    
    with col2:
        if st.button("🖼️ OCR (escaneados)"):
            with st.spinner("OCR en progreso..."):
                doc = Document()
                with pdfplumber.open("temp.pdf") as pdf:
                    for i, page in enumerate(pdf.pages):
                        st.write(f"OCR página {i+1}...")
                        image = page.to_image(resolution=200).original
                        text = pytesseract.image_to_string(image, lang="spa")
                        doc.add_paragraph(text)
                
                buffer = io.BytesIO()
                doc.save(buffer)
                buffer.seek(0)
                
                st.download_button(
                    "📥 Descargar Word OCR",
                    buffer,
                    "documento_ocr.docx",
                    "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
                )
    
    # Info archivo
    st.success("✅ Listo para usar en móvil/PC")
