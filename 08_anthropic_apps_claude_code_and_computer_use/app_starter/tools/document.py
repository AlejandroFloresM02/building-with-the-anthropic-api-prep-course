from pathlib import Path
from markitdown import MarkItDown, StreamInfo
from io import BytesIO
from pydantic import Field

SUPPORTED_EXTENSIONS = {"pdf", "docx"}


def binary_document_to_markdown(binary_data: bytes, file_type: str) -> str:
    """Converts binary document data to markdown-formatted text."""
    md = MarkItDown()
    file_obj = BytesIO(binary_data)
    stream_info = StreamInfo(extension=file_type)
    result = md.convert(file_obj, stream_info=stream_info)
    return result.text_content


def document_path_to_markdown(
    file_path: str = Field(
        description="Path to a PDF or DOCX file on the server's filesystem"
    ),
) -> str:
    """Convert a PDF or DOCX file on disk to markdown text.

    Reads the file at the given path, works out its type from the file
    extension (case-insensitive), and converts its contents to markdown.
    Supported extensions: .pdf, .docx. Raises an error if the file does
    not exist, is not a regular file, or has an unsupported extension.

    When to use:
    - When you need to read the text content of a PDF or Word document
    - When you want a document's structure (headings, lists, tables) as markdown

    Examples:
    >>> document_path_to_markdown("/docs/report.pdf")
    '# Report\\n\\nQuarterly results...'
    >>> document_path_to_markdown("notes.docx")
    '- First item\\n- Second item'
    """
    path = Path(file_path).expanduser()

    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")
    if not path.is_file():
        raise ValueError(f"Path is not a file: {file_path}")

    file_type = path.suffix.lower().lstrip(".")
    if file_type not in SUPPORTED_EXTENSIONS:
        supported = ", ".join(f".{ext}" for ext in sorted(SUPPORTED_EXTENSIONS))
        raise ValueError(
            f"Unsupported file type '{path.suffix or '(none)'}'. "
            f"Supported types: {supported}"
        )

    binary_data = path.read_bytes()
    return binary_document_to_markdown(binary_data, file_type)
