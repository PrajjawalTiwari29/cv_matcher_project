import io
import pypdf
from core.logger import logger

def extract_text_from_pdf(file_bytes: bytes) -> str:
    """Extracts raw text from a PDF file in memory."""
    try:
        # Load the byte stream into the PDF reader
        reader = pypdf.PdfReader(io.BytesIO(file_bytes))
        text = ""
        
        # Iterate over all pages and extract text
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
                
        return text.strip()
    except Exception as e:
        logger.error("pdf_parsing_error", error=str(e))
        raise ValueError(f"Could not extract text from the provided PDF: {str(e)}")
