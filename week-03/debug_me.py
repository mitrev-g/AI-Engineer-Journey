def make_batches(items: list[str], size: int) -> list[list[str]]:
    """Split items into batches of `size` (the last batch may be smaller)."""
    batches = []
    for start in range(0, len(items), size):
        batches.append(items[start:start + size])
    return batches


if __name__ == "__main__":
    texts = [f"doc{i}" for i in range(7)]
    batches = make_batches(texts, 3)
    sent = sum(len(b) for b in batches)
    print(f"{len(texts)} texts -> {len(batches)} batches, {sent} texts sent")