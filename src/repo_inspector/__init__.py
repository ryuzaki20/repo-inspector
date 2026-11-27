import re
from collections import Counter


def analyze_text(text: str) -> dict:
    # Count lines and characters
    lines = len(text.splitlines())
    characters = len(text)

    # Extract words (case-insensitive, ignoring punctuation)
    words_list = re.findall(r"[a-z]+", text.lower())
    words = len(words_list)

    # Count word frequencies
    frequency = Counter(words_list)

    # Sort by frequency (descending), then alphabetically
    top_words = sorted(
        frequency.items(),
        key=lambda item: (-item[1], item[0])
    )[:5]

    # Return the result
    result = {
        "lines": lines,
        "words": words,
        "characters": characters,
        "top_words": top_words
    }

    return result