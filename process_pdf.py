import fitz  # PyMuPDF
import io

def pdf_to_images_bytes(pdf_path, dpi=200):
    """
    Converts each page of a PDF into an in-memory JPEG image.
    Returns a list of (page_number, image_bytes) tuples.
    """
    doc = fitz.open(pdf_path)
    images = []

    for i, page in enumerate(doc, start=1):
        # Render each page to a pixmap (image)
        pix = page.get_pixmap(dpi=dpi)

        # Convert pixmap to bytes in memory
        image_bytes = pix.tobytes("jpeg")

        # Append (page_number, image_bytes)
        images.append((i, image_bytes))

    doc.close()
    return images