from docx import Document
from deep_translator import GoogleTranslator
import tempfile

def traducir_docx(file_storage):
    # Guardar archivo temporalmente
    with tempfile.NamedTemporaryFile(delete=False, suffix=".docx") as temp_input:
        file_storage.save(temp_input.name)
        print(f"[INFO] Archivo recibido: {file_storage.filename}")
        print(f"[INFO] Guardado temporalmente en: {temp_input.name}")

    # Traducir contenido
    try:
        doc = Document(temp_input.name)
        doc_es = Document()
        translator = GoogleTranslator(source='en', target='es')

        for para in doc.paragraphs:
            text = para.text
            if text.strip():
                translated_text = translator.translate(text)
                new_para = doc_es.add_paragraph(translated_text)
                new_para.style = para.style

    except Exception as e:
        print(f"[ERROR] Fallo en la traducción: {str(e)}")
        raise e

    # Guardar archivo traducido
    temp_output = tempfile.NamedTemporaryFile(delete=False, suffix=".docx")
    doc_es.save(temp_output.name)
    print(f"[INFO] Archivo traducido guardado en: {temp_output.name}")
    print("[INFO] Enviando archivo traducido al navegador...")

    return temp_output.name

