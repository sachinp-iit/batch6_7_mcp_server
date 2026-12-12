from pathlib import Path

from langchain_core.documents import Document


def load_transcript(path: str | Path) -> Document:
    """Load a transcript .txt file into a LangChain Document class instance."""

    # Convert the supplied path into a Path object.
    file_path = Path(path)

    # Check that the transcript file exists.
    if not file_path.is_file():
        raise ValueError(f"Transcript not found: {file_path}")

    # Only accept plain-text transcript files.
    if file_path.suffix.lower() != ".txt":
        raise ValueError(f"Only .txt files are supported: {file_path}")

    # Read the transcript using UTF-8 encoding.
    content = file_path.read_text(encoding="utf-8")

    # Reject files that contain no meaningful text.
    if not content.strip():
        raise ValueError(f"Transcript is empty: {file_path}")

    # Convert the transcript into a LangChain Document with source metadata.
    return Document(
        page_content=content,
        metadata={
            "source": str(file_path.resolve()),
            "filename": file_path.name,
        },
    )
