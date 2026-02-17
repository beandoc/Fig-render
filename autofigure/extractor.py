import fitz  # PyMuPDF
from typing import Optional
from .config import Config

class MethodologyExtractor:
    def __init__(self, config: Config):
        self.config = config

    def extract(self, paper_path: str) -> str:
        if paper_path.endswith(".pdf"):
            return self._extract_from_pdf(paper_path)
        else:
            return self._extract_from_text(paper_path)

    def _extract_from_pdf(self, pdf_path: str) -> str:
        doc = fitz.open(pdf_path)
        text = ""
        for page in doc:
            text += page.get_text()
        
        # Simplified extraction logic: look for Methodology or similar sections
        # In a real scenario, we might use an LLM to find and summarize the methodology
        return text[:5000] # Limit for token budget

    def _extract_from_text(self, path: str) -> str:
        with open(path, "r") as f:
            return f.read()
