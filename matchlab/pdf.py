from io import BytesIO
from pypdf import PdfReader


def extract(data):
    if len(data) > 3_000_000 or not data.startswith(b"%PDF-"):
        raise ValueError("Choose a PDF under 3 MB.")
    try:
        pdf = PdfReader(BytesIO(data))
        if pdf.is_encrypted or len(pdf.pages) > 8:
            raise ValueError
        text = "\n".join(page.extract_text() or "" for page in pdf.pages).strip()
    except Exception as exc:
        raise ValueError("Use an unencrypted PDF with up to eight pages.") from exc
    if not text or len(text) > 20000:
        raise ValueError("Paste selectable resume text up to 20,000 characters.")
    return text
