import streamlit as st
import PyPDF2
import pdfplumber
import io
from typing import Union

class DocumentProcessor:
    """
    Handles document processing and text extraction from various file formats
    """
    
    def __init__(self):
        pass
    
    def extract_text(self, uploaded_file) -> str:
        """
        Extract text from uploaded file based on file type
        
        Args:
            uploaded_file: Streamlit uploaded file object
            
        Returns:
            str: Extracted text content
            
        Raises:
            Exception: If file processing fails
        """
        try:
            file_type = uploaded_file.type
            file_content = uploaded_file.read()
            
            if file_type == "application/pdf":
                return self._extract_pdf_text(file_content)
            elif file_type == "text/plain":
                return self._extract_text_content(file_content)
            else:
                raise Exception(f"Unsupported file type: {file_type}")
                
        except Exception as e:
            raise Exception(f"Failed to process document: {str(e)}")
    
    def _extract_pdf_text(self, file_content: bytes) -> str:
        """
        Extract text from PDF file using pdfplumber as primary method
        Falls back to PyPDF2 if pdfplumber fails
        
        Args:
            file_content: PDF file content as bytes
            
        Returns:
            str: Extracted text
        """
        text = ""
        
        try:
            # Primary method: pdfplumber (better for complex layouts)
            with pdfplumber.open(io.BytesIO(file_content)) as pdf:
                for page in pdf.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + "\n\n"
            
            if text.strip():
                return text.strip()
                
        except Exception as e:
            st.warning(f"pdfplumber extraction failed, trying PyPDF2: {str(e)}")
        
        try:
            # Fallback method: PyPDF2
            pdf_reader = PyPDF2.PdfReader(io.BytesIO(file_content))
            
            for page_num in range(len(pdf_reader.pages)):
                page = pdf_reader.pages[page_num]
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n\n"
            
            if text.strip():
                return text.strip()
            else:
                raise Exception("No text could be extracted from PDF")
                
        except Exception as e:
            raise Exception(f"PDF text extraction failed with both methods: {str(e)}")
    
    def _extract_text_content(self, file_content: bytes) -> str:
        """
        Extract text from plain text file
        
        Args:
            file_content: Text file content as bytes
            
        Returns:
            str: Decoded text content
        """
        try:
            # Try UTF-8 first
            text = file_content.decode('utf-8')
            return text.strip()
        except UnicodeDecodeError:
            try:
                # Fallback to latin-1
                text = file_content.decode('latin-1')
                return text.strip()
            except Exception as e:
                raise Exception(f"Failed to decode text file: {str(e)}")
    
    def validate_document_content(self, content: str, min_length: int = 100) -> bool:
        """
        Validate that extracted content is meaningful
        
        Args:
            content: Extracted text content
            min_length: Minimum required length
            
        Returns:
            bool: True if content is valid
        """
        if not content or len(content.strip()) < min_length:
            return False
        
        # Check if content contains meaningful text (not just symbols/numbers)
        words = content.split()
        if len(words) < 10:
            return False
            
        return True
    
    def get_document_summary(self, content: str) -> dict:
        """
        Get basic statistics about the document
        
        Args:
            content: Document text content
            
        Returns:
            dict: Document statistics
        """
        words = content.split()
        sentences = content.split('.')
        paragraphs = content.split('\n\n')
        
        return {
            'character_count': len(content),
            'word_count': len(words),
            'sentence_count': len(sentences),
            'paragraph_count': len(paragraphs),
            'avg_words_per_sentence': len(words) / max(len(sentences), 1)
        }
