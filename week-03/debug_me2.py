def add_message(text: str, history: list[str] | None = None) -> list[str]:
    if history is None:
        history = []          # a NEW list, created on every call that needs one
    history.append(text)
    return history


if __name__ == "__main__":
    chat_a = add_message("hi from A")
    chat_b = add_message("hi from B")
    print("A:", chat_a)
    print("B:", chat_b)