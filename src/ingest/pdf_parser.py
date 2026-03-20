import pdfplumber
import os

def parse_pdf(file_path):
    """
    Parses a PDF file and returns the text content.
    """
    if not os.path.exists(file_path):
        print(f"Error: File {file_path} not found.")
        return ""

    text = ""
    try:
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                text += page.extract_text() or ""
                text += "\n"
    except Exception as e:
        print(f"Error parsing PDF {file_path}: {e}")
        
    return text

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        test_file = sys.argv[1]
        content = parse_pdf(test_file)
        print(f"Extracted {len(content)} characters.")
