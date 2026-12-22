def capitalize_words(text: str) -> str:
    """
    Capitalize the first letter of each word.
    """
    return " ".join(word.capitalize() for word in text.split())



