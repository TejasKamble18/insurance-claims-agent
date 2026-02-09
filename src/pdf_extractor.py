"""
PDF text extraction utilities
"""
import pdfplumber
from typing import Optional
from pathlib import Path


class PDFExtractor:
    """Extract text from PDF documents"""
    
    def __init__(self, pdf_path: str):
        """
        Initialize PDF extractor
        
        Args:
            pdf_path: Path to PDF file
        """
        self.pdf_path = Path(pdf_path)
        if not self.pdf_path.exists():
            raise FileNotFoundError(f"PDF file not found: {pdf_path}")
    
    def extract_text(self) -> str:
        """
        Extract all text from PDF
        
        Returns:
            Extracted text as string
        """
        text_content = []
        
        try:
            with pdfplumber.open(self.pdf_path) as pdf:
                for page_num, page in enumerate(pdf.pages, 1):
                    page_text = page.extract_text()
                    if page_text:
                        text_content.append(f"--- Page {page_num} ---\n{page_text}")
            
            return "\n\n".join(text_content)
        
        except Exception as e:
            raise Exception(f"Error extracting text from PDF: {str(e)}")
    
    def extract_tables(self) -> list:
        """
        Extract tables from PDF
        
        Returns:
            List of tables (each table is a list of rows)
        """
        all_tables = []
        
        try:
            with pdfplumber.open(self.pdf_path) as pdf:
                for page in pdf.pages:
                    tables = page.extract_tables()
                    if tables:
                        all_tables.extend(tables)
            
            return all_tables
        
        except Exception as e:
            raise Exception(f"Error extracting tables from PDF: {str(e)}")
    
    def get_metadata(self) -> dict:
        """
        Get PDF metadata
        
        Returns:
            Dictionary with metadata
        """
        try:
            with pdfplumber.open(self.pdf_path) as pdf:
                return {
                    "pages": len(pdf.pages),
                    "metadata": pdf.metadata
                }
        except Exception as e:
            return {"error": str(e)}


def extract_text_from_file(file_path: str) -> str:
    """
    Extract text from a file (PDF or TXT)
    
    Args:
        file_path: Path to file
        
    Returns:
        Extracted text
    """
    path = Path(file_path)
    
    if path.suffix.lower() == '.pdf':
        extractor = PDFExtractor(file_path)
        return extractor.extract_text()
    elif path.suffix.lower() == '.txt':
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    else:
        raise ValueError(f"Unsupported file format: {path.suffix}")
