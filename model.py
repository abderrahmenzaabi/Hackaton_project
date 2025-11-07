# main.py
import os
import json
from dotenv import load_dotenv
import google.genai as genai
from google.genai import types
from process_pdf import pdf_to_images_bytes

# ───────────────────────────────────────────────────────────────
#  Load Gemini API key
# ───────────────────────────────────────────────────────────────
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("❌ GEMINI_API_KEY not found in .env file.")

client = genai.Client(api_key=api_key)

# ───────────────────────────────────────────────────────────────
#  Helper: Extract student info from a single image page
# ───────────────────────────────────────────────────────────────
def extract_student_info_from_image(image_bytes):
    """
    Extract student name(s) and grade(s) directly from an image page using Gemini.
    Returns JSON text or raw model output.
    """
    image_part = types.Part.from_bytes(data=image_bytes, mime_type="image/jpeg")

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=[
            image_part,
            types.Part.from_text(
                text=(
                    "You are an OCR and table extraction assistant. "
                    "From this image of a report card or grade sheet, "
                    "extract all students' full names and their grades. "
                    "Return **raw JSON only**, without any Markdown, code fences, or explanations. "
                    <<
                    "Return valid JSON in the format:\n"
                    "[{\"student_name\": \"...\", \"grade\": \"...\"}, ...]"
                )
            ),
        ],
    )

    return response.text


# ───────────────────────────────────────────────────────────────
#  Main: Convert PDF → Images → Extract Info
# ───────────────────────────────────────────────────────────────
def extract_student_info_from_pdf(pdf_path):
    pages = pdf_to_images_bytes(pdf_path)
    extracted_data = []

    for page_num, img_bytes in pages:
        print(f"📄 Processing page {page_num}...")

        output_text = extract_student_info_from_image(img_bytes)

        try:
            parsed = json.loads(output_text)
        except json.JSONDecodeError:
            parsed = {"raw_output": output_text}

        extracted_data.append({
            "page": page_num,
            "results": parsed,
        })

    return extracted_data


# ───────────────────────────────────────────────────────────────
#  Run Example
# ───────────────────────────────────────────────────────────────
if __name__ == "__main__":
    pdf_path = "note1.pdf"  # Put your PDF file here
    results = extract_student_info_from_pdf(pdf_path)

    print("\n🎯 Final Extracted Info:")
    print(json.dumps(results, indent=2))
