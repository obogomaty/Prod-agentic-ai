def is_safe_input(text: str):
    banned = ["import", "os", "system", "__", "eval", "exec"]
    return not any(b in text.lower() for b in banned)