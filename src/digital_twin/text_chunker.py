import math
import re


def split_large_content(content, chunk_size):
    """
    Split oversized content into reasonably balanced chunks.
    Preserve paragraph boundaries where possible.
    """

    paragraphs = [
        paragraph.strip()
        for paragraph in re.split(r"\n\s*\n", content)
        if paragraph.strip()
    ]

    content_chunks = []
    current_paragraphs = []
    current_word_count = 0

    for paragraph in paragraphs:

        paragraph_words = paragraph.split()
        paragraph_count = len(paragraph_words)

        # Split exceptionally large paragraphs
        if paragraph_count > chunk_size:

            if current_paragraphs:
                content_chunks.append("\n\n".join(current_paragraphs))
                current_paragraphs = []
                current_word_count = 0

            number_of_chunks = math.ceil(paragraph_count / chunk_size)
            words_per_chunk = math.ceil(paragraph_count / number_of_chunks)

            for i in range(0, paragraph_count, words_per_chunk):
                part = paragraph_words[i:i + words_per_chunk]
                content_chunks.append(" ".join(part))

            continue

        # Start a new chunk if the size limit would be exceeded
        if current_word_count + paragraph_count > chunk_size:

            content_chunks.append("\n\n".join(current_paragraphs))

            current_paragraphs = []
            current_word_count = 0

        current_paragraphs.append(paragraph)
        current_word_count += paragraph_count

    # Save remaining paragraphs
    if current_paragraphs:
        content_chunks.append("\n\n".join(current_paragraphs))

    return content_chunks


def chunk_text(text, chunk_size=150):
    """
    Split a Markdown document into hierarchical chunks.

    Each chunk contains its heading, parent heading,
    and original text content.
    """

    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than zero.")

    lines = text.splitlines()

    sections = []
    heading_stack = []

    current_heading = None
    current_parent = None
    current_content = []

    def save_section():

        content = "\n".join(current_content).strip()

        if not content:
            return

        sections.append({
            "heading": current_heading,
            "parent_heading": current_parent,
            "content": content
        })

    for line in lines:

        heading_match = re.match(r"^(#{1,6})\s+(.+)", line)

        if heading_match:

            # Save the previous section
            save_section()

            heading_level = len(heading_match.group(1))
            heading_text = heading_match.group(2).strip()

            # Remove headings at the same or deeper level
            heading_stack = [
                item for item in heading_stack
                if item["level"] < heading_level
            ]

            # Identify the immediate parent heading
            if heading_stack:
                parent_heading = heading_stack[-1]["heading"]
            else:
                parent_heading = None

            # Update the heading hierarchy
            heading_stack.append({
                "level": heading_level,
                "heading": heading_text
            })

            current_heading = heading_text
            current_parent = parent_heading
            current_content = []

        else:
            current_content.append(line)

    # Save the final section
    save_section()

    # Split oversized sections and build final chunk records
    chunks = []

    for section in sections:

        content_parts = split_large_content(
            section["content"],
            chunk_size
        )

        for part in content_parts:

            chunks.append({
                "heading": section["heading"],
                "parent_heading": section["parent_heading"],
                "content": part
            })

    return chunks
