import io
import re
from typing import Tuple

from docx import Document
from fastapi import UploadFile
from pdfminer.high_level import extract_text as pdf_extract_text


def _clean_text(text: str) -> str:
    text = text.replace("\x00", " ")
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


async def extract_text_from_upload(file: UploadFile) -> Tuple[str, str]:
    filename = file.filename or "resume"
    content_type = (file.content_type or "").lower()

    data = await file.read()

    if filename.lower().endswith(".pdf") or "pdf" in content_type:
        text = pdf_extract_text(io.BytesIO(data))
        return filename, _clean_text(text)

    if (
        filename.lower().endswith(".docx")
        or "word" in content_type
        or "officedocument" in content_type
    ):
        doc = Document(io.BytesIO(data))
        text = "\n".join([p.text for p in doc.paragraphs])
        return filename, _clean_text(text)

    if (
        filename.lower().endswith(".txt")
        or "text" in content_type
        or content_type == "application/octet-stream"
    ):
        text = data.decode("utf-8", errors="ignore")
        return filename, _clean_text(text)

    text = data.decode("utf-8", errors="ignore")
    return filename, _clean_text(text)
