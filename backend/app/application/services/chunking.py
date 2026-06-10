class TextChunker:
    def __init__(self, chunk_size: int = 500, chunk_overlap: int = 50) -> None:
        self._chunk_size = chunk_size
        self._chunk_overlap = chunk_overlap

    def chunk(self, text: str) -> list[str]:
        text = text.strip()
        if not text:
            return []

        if len(text) <= self._chunk_size:
            return [text]

        chunks: list[str] = []
        start = 0
        while start < len(text):
            end = start + self._chunk_size
            chunk = text[start:end]

            if end < len(text):
                break_at = max(chunk.rfind("\n"), chunk.rfind(". "), chunk.rfind(" "))
                if break_at > self._chunk_size // 2:
                    chunk = chunk[: break_at + 1]
                    end = start + len(chunk)

            chunk = chunk.strip()
            if chunk:
                chunks.append(chunk)

            if end >= len(text):
                break
            start = max(end - self._chunk_overlap, start + 1)

        return chunks
