import streamlit as st
from pypdf import PdfWriter
import io

st.set_page_config(page_title="Unificador de PDF", page_icon="📄")

st.title("📄 Unir Meus PDFs")
st.write("Selecione os arquivos abaixo para gerar um único PDF.")

# 1. Upload de múltiplos arquivos
arquivos_carregados = st.file_uploader(
    "Escolha os arquivos PDF", 
    type="pdf", 
    accept_multiple_files=True
)

if arquivos_carregados:
    st.success(f"{len(arquivos_carregados)} arquivos selecionados.")
    
    # Botão para processar
    if st.button("Mesclar PDFs"):
        merger = PdfWriter()
        
        try:
            for pdf in arquivos_carregados:
                merger.append(pdf)
            
            # 2. Criar um buffer na memória para o arquivo de saída
            output_pdf = io.BytesIO()
            merger.write(output_pdf)
            merger.close()
            
            # 3. Botão de download
            st.download_button(
                label="📥 Baixar PDF Unido",
                data=output_pdf.getvalue(),
                file_name="pdf_final_unido.pdf",
                mime="application/pdf"
            )
            st.balloons()
            
        except Exception as e:
            st.error(f"Erro ao processar: {e}")