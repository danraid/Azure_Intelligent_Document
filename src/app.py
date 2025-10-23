import streamlit as st
from services.blob_service import upload_blob
from services.credit_card_service import analyze_credit_card
from azure.core.credentials import AzureKeyCredential


def configure_interface():
    st.title("Azure Intelligent Document Processing")
    uploaded_file = st.file_uploader("Upload your document", type=["jpg", "png", "jpeg"])

    if uploaded_file is not None:
        fileName = uploaded_file.name
        # send to blob storage
        blob_url = upload_blob(uploaded_file, fileName)
        if blob_url:
            st.write(f"File {fileName} uploaded successfully to Blob Storage")
            credit_card_info = analyze_credit_card(blob_url) #call function to analyze document
            show_image_and_validation(blob_url, credit_card_info)

        else:
            st.write(f"Failed to upload the file {fileName} to Blob Storage.")

def show_image_and_validation(blob_url, credit_card_info):
    st.image(blob_url, caption="Imagem enviada", use_container_width=True)
    st.write("Resultado da validação:")
    if credit_card_info and credit_card_info["card_name"]:
        st.markdown("<h1 style='color: green;'>Cartão Válido</h1>", unsafe_allow_html=True)
        st.write(f"Nome do Titular: {credit_card_info['card_name']}")
        st.write(f"Banco Emissor: {credit_card_info['bank_name']}")
        st.write(f"Data de Validade: {credit_card_info['expiry_date']}")
    else:
        st.markdown("<h1 style='color: red;'>Cartão Inválido</h1>", unsafe_allow_html=True)
        st.write("Este não é um cartão de crédito válido.")

if __name__ == "__main__":
    configure_interface()                                                                  