from pathlib import Path

KNOWLEDGE_FOLDER = Path(__file__).parent.parent / "knowledge"


def load_chunks() -> list[dict]:
    """Cut every WCAG note into chunks: one chunk for each "## heading"."""
    chunks = []
    for file in sorted(KNOWLEDGE_FOLDER.glob("*.md")):
        _, header, body = file.read_text(encoding="utf-8").split("---\n", 2)
        info = dict(line.split(": ", 1) for line in header.strip().splitlines())

        for part in body.split("## ")[1:]:
            section, content = part.split("\n", 1)
            chunks.append(
                {
                    "criterion": info["criterion"],
                    "title": info["title"],
                    "section": section,
                    "content": content.strip(),
                    "source_url": info["source"],
                }
            )
    return chunks