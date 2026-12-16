import re


def chunk_text(text, chunk_size=150):
    """
    Split a Markdown document into chunks using headings
    as natural boundaries.

    Large sections are further divided by word count.
    Original text and formatting are preserved.
    """

    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than zero.")

    lines = text.splitlines()

    sections = []
    current_section = []

    for line in lines:

        # Detect Markdown headings
        is_heading = re.match(r"^#{1,6}\s+", line)

        if is_heading and current_section:

            section_text = "\n".join(current_section).strip()

            if section_text:
                sections.append(section_text)

            current_section = []

        current_section.append(line)

    # Save the final section
    if current_section:

        section_text = "\n".join(current_section).strip()

        if section_text:
            sections.append(section_text)

    # Split oversized sections
    chunks = []

    for section in sections:

        words = section.split()

        if len(words) <= chunk_size:
            chunks.append(section)
            continue

        # Preserve the section heading in each sub-chunk
        heading_match = re.match(r"^(#{1,6}\s+.*)", section)

        if heading_match:
            heading = heading_match.group(1)
            content = section[len(heading):].strip()
        else:
            heading = ""
            content = section

        content_words = content.split()

        for i in range(0, len(content_words), chunk_size):

            part = content_words[i:i + chunk_size]

            chunk = " ".join(part)

            if heading:
                chunk = heading + "\n" + chunk

            chunks.append(chunk)

    return chunks
