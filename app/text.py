def clean_quote(text: str, max_chars: int = 2000) -> str:
    """Collapse whitespace and cut the text to max_chars characters."""
    return " ".join(text.split())[:max_chars]
