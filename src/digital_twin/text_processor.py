import re


STOP_WORDS = {
    "a", "an", "and", "are", "as", "at", "be", "been",
    "but", "by", "can", "do", "does", "for", "from",
    "had", "has", "have", "he", "her", "his", "how",
    "i", "if", "in", "into", "is", "it", "its", "me",
    "my", "of", "on", "or", "our", "she", "that",
    "the", "their", "them", "there", "they", "this",
    "to", "was", "we", "were", "what", "when", "where",
    "which", "who", "why", "will", "with", "you", "your",
    "tell"
}


def preprocess_text(text):
    """
    Normalize text for information retrieval.

    Removes punctuation, converts text to lowercase,
    and removes common stop words.
    """

    text = text.lower()

    words = re.findall(r"\b[a-z0-9]+\b", text)

    meaningful_words = []

    for word in words:
        if word not in STOP_WORDS:
            meaningful_words.append(word)

    return " ".join(meaningful_words)

