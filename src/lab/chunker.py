def sliding_chunks(words: list[str], size: int, overlap: int) -> list[list[str]]:
    if size <= 0 or overlap >= size:
        raise ValueError('size must be > 0 and overlap < size')
    step = size - overlap
    return [words[i : i + size] for i in range(0, len(words), step)]
