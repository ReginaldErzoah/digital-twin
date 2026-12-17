import re


def chunk_document(
    content: str,
    chunk_size: int = 1000,
    chunk_overlap: int = 150,
) -> list[dict]:
    """
    Split a Markdown document into smaller chunks.

    Each chunk contains its text and the heading it belongs to.
    """

    if not content.strip():
        return []

    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than zero.")

    if chunk_overlap < 0 or chunk_overlap >= chunk_size:
        raise ValueError(
            "chunk_overlap must be non-negative and smaller than chunk_size."
        )

    sections = []
    current_heading = "Introduction"
    current_content = []

    # Divide the document whenever a Markdown heading is encountered.
    for line in content.splitlines():

        heading_match = re.match(r"^#{1,6}\s+(.+)", line)

        if heading_match:
            if current_content:
                sections.append(
                    (current_heading, "\n".join(current_content).strip())
                )

            current_heading = heading_match.group(1).strip()
            current_content = []

        else:
            current_content.append(line)

    # Add the final section.
    if current_content:
        sections.append(
            (current_heading, "\n".join(current_content).strip())
        )

    chunks = []

    for heading, section_content in sections:

        if not section_content:
            continue

        words = section_content.split()
        current_chunk = []
        current_length = 0

        def save_chunk(chunk_heading, chunk_words):
            if chunk_words:
                chunks.append(
                {
                "text": f"{chunk_heading}\n\n{' '.join(chunk_words)}",
                "heading": chunk_heading,
                "chunk_index": len(chunks),
            }
        )

        for word in words:

            word_length = len(word) + 1

            if current_length + word_length > chunk_size and current_chunk:

                save_chunk(heading, current_chunk)

                # Retain the end of the previous chunk as overlap.
                overlap_words = []
                overlap_length = 0

                for previous_word in reversed(current_chunk):
                    if overlap_length + len(previous_word) + 1 > chunk_overlap:
                        break

                    overlap_words.insert(0, previous_word)
                    overlap_length += len(previous_word) + 1

                current_chunk = overlap_words
                current_length = overlap_length

            current_chunk.append(word)
            current_length += word_length

        save_chunk(heading, current_chunk)

    return chunks
