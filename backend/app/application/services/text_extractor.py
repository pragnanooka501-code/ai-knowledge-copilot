from pathlib import Path

from docx import Document as DocxDocument
from pypdf import PdfReader


class TextExtractor:
    @staticmethod
    def extract(file_path: str, file_type: str) -> str:
        path = Path(file_path)
        ext = file_type.lower().lstrip(".")

        if ext == "pdf":
            return TextExtractor._extract_pdf(path)
        if ext == "docx":
            return TextExtractor._extract_docx(path)
        if ext == "txt":
            return TextExtractor._extract_txt(path)

        raise ValueError(f"Unsupported file type: {file_type}")

    @staticmethod
    def _extract_pdf(path: Path) -> str:
        reader = PdfReader(str(path))
        pages = [page.extract_text() or "" for page in reader.pages]
        return "\n".join(pages).strip()

    @staticmethod
    def _extract_docx(path: Path) -> str:
        doc = DocxDocument(str(path))
        paragraphs = [p.text for p in doc.paragraphs if p.text.strip()]
        return "\n".join(paragraphs).strip()

    @staticmethod
    def _extract_txt(path: Path) -> str:
        return path.read_text(encoding="utf-8", errors="replace").strip()
