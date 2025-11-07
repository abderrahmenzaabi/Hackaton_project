import fitz  # PyMuPDF
import io
import json
from model import extract_table_from_image

def process_pdf(pdf_path):
    doc = fitz.open(pdf_path)
    full_data = {}
    for i, page in enumerate(doc, start=1):
        pix = page.get_pixmap(dpi=200)
        image_bytes = pix.tobytes("jpeg")
        output_text = extract_table_from_image(image_bytes)
        try:
            parsed = json.loads(output_text)
        except Exception:
            parsed = {"raw_output": output_text}
        full_data[f"page_{i}"] = parsed
    return full_data

if __name__ == "__main__":
    pdf_path = "note1.pdf"
    result = process_pdf(pdf_path)
    print(json.dumps(result, indent=2))
