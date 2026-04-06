from typing import Optional, BinaryIO


def extract_text_from_file(file_stream: BinaryIO) -> Optional[str]:
    """
    Extract text from PDF, TXT, or DOCX using file stream.

    Args:
        file_stream (BinaryIO): File-like object (e.g., from upload)
        filename (str): Name of file (used to detect extension)

    Returns:
        str: Extracted text
        None: If extraction fails or unsupported format
    """
    
    filename = getattr(file_stream, "name", "unknown_file")
    file_ext = filename.lower().split('.')[-1]

    try:
        # TXT FILE
        if file_ext == "txt":
            content = file_stream.read()
            return content.decode("utf-8", errors="ignore")

        # PDF FILE
        elif file_ext == "pdf":
            from pypdf import PdfReader

            reader = PdfReader(file_stream)
            text = []

            for page in reader.pages:
                content = page.extract_text()
                if content:
                    text.append(content)

            return "\n".join(text)

        # DOCX FILE
        elif file_ext == "docx":
            from docx import Document  # type: ignore

            doc = Document(file_stream)
            text = []

            for para in doc.paragraphs:
                if para.text.strip():
                    text.append(para.text)

            return "\n".join(text)

        # UNSUPPORTED FORMAT
        else:
            print(f"[ERROR] Unsupported file format: .{file_ext}")
            return None

    except Exception as e:
        print(f"[ERROR] Failed to extract text: {e}")
        return None