import fitz  # PyMuPDF

def extract_pdf_text(pdf_path, max_pages=2):
    doc = fitz.open(pdf_path)
    text = ""

    for page_num in range(min(max_pages, len(doc))):
        text += doc[page_num].get_text()

    doc.close()
    return text
