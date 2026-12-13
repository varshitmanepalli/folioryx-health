from collections.abc import Iterable
from dataclasses import dataclass
from io import BytesIO
from pathlib import PurePath
from zipfile import BadZipFile, ZipFile

from docx import Document
from docx.opc.exceptions import PackageNotFoundError
from docx.table import Table
from lxml.etree import XMLSyntaxError
from pypdf import PdfReader
from pypdf.errors import PyPdfError

MAX_PDF_PAGES = 100
MAX_DOCX_EXPANDED_BYTES = 32 * 1024 * 1024
MAX_PREVIEW_CHARACTERS = 20_000


class DocumentError(Exception):
    pass


@dataclass(frozen=True)
class DocumentPreview:
    name: str
    text: str
    truncated: bool


def extract_preview(filename: str, contents: bytes) -> DocumentPreview:
    filename = filename.replace("\\", "/").rsplit("/", 1)[-1]
    match PurePath(filename).suffix.lower():
        case ".txt" | ".md":
            try:
                parts = [contents.decode("utf-8-sig")]
            except UnicodeDecodeError as error:
                raise DocumentError("Save the text document as UTF-8 and try again.") from error
        case ".pdf":
            parts = pdf_sections(contents)
        case ".docx":
            parts = docx_sections(contents)
        case _:
            raise DocumentError("Choose a PDF, DOCX, TXT, or Markdown document.")

    text = collect_preview(parts)
    if not text:
        raise DocumentError("No readable text was found. Scanned pages require OCR.")
    return DocumentPreview(filename, text[:MAX_PREVIEW_CHARACTERS], len(text) > MAX_PREVIEW_CHARACTERS)


def collect_preview(parts: Iterable[str]) -> str:
    selected = []
    remaining = MAX_PREVIEW_CHARACTERS + 1
    for part in parts:
        text = part.strip()
        if not text:
            continue
        if selected:
            selected.append("\n\n"[:remaining])
            remaining -= min(2, remaining)
        selected.append(text[:remaining])
        remaining -= min(len(text), remaining)
        if not remaining:
            break
    return "".join(selected)


def pdf_sections(contents: bytes) -> Iterable[str]:
    try:
        reader = PdfReader(BytesIO(contents))
        if reader.is_encrypted:
            raise DocumentError("Upload an unlocked copy of the PDF.")
        if len(reader.pages) > MAX_PDF_PAGES:
            raise DocumentError(f"Choose a PDF with {MAX_PDF_PAGES} pages or fewer.")
        for page in reader.pages:
            yield page.extract_text()
    except (PyPdfError, RecursionError, TypeError, ValueError, EOFError) as error:
        raise DocumentError("This PDF could not be read. Try opening and resaving it.") from error


def docx_sections(contents: bytes) -> Iterable[str]:
    try:
        with ZipFile(BytesIO(contents)) as archive:
            expanded_bytes = sum(entry.file_size for entry in archive.infolist())
        if expanded_bytes > MAX_DOCX_EXPANDED_BYTES:
            raise DocumentError("This DOCX expands beyond the preview limit.")
        document = Document(BytesIO(contents))
    except (BadZipFile, PackageNotFoundError, KeyError, XMLSyntaxError, RuntimeError) as error:
        raise DocumentError("This DOCX could not be read. Try opening and resaving it.") from error

    for block in document.iter_inner_content():
        if isinstance(block, Table):
            for row in block.rows:
                yield " | ".join(cell.text for cell in row.cells)
        else:
            yield block.text
