import pypdf
import sys

def extract_text(pdf_path):
    try:
        reader = pypdf.PdfReader(pdf_path)
        text = ""
        for page in reader.pages:
            text += page.extract_text() + "\n---PAGE_BREAK---\n"
        return text
    except Exception as e:
        return f"Error: {e}"

if __name__ == "__main__":
    for path in sys.argv[1:]:
        print(f"--- FILE: {path} ---")
        print(extract_text(path))
