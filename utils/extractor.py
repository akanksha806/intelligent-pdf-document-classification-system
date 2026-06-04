import pdfplumber

def extract_text(pdf_path):
    """
    Extract text from a PDF file.
    Returns extracted text or None if an error occurs.
    """

    try:
        text = ""

        with pdfplumber.open(pdf_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()

                if page_text:
                    text += page_text + "\n"

        return text

    except Exception as e:
        print(f"Error processing {pdf_path}: {e}")
        return None