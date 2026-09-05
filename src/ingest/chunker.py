import re
from typing import List, Dict, Any

def chunk_text(text: str, chunk_size: int = 1000, overlap: int = 100, min_chunk_size: int = 50) -> List[str]:
    """
    Sliding window chunking for long text with minimum chunk size filter
    and boundary preservation.
    """
    if not text or not text.strip():
        return []

    text = text.strip()
    if len(text) <= chunk_size:
        return [text]

    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]

        # Avoid orphan tiny chunks at end if possible
        if len(chunk.strip()) >= min_chunk_size:
            chunks.append(chunk.strip())
        elif chunks and len(chunk.strip()) > 0:
            # Append remaining characters to previous chunk
            chunks[-1] = chunks[-1] + " " + chunk.strip()

        start += (chunk_size - overlap)
        if start >= len(text):
            break

    return chunks

def format_activity_chunk(activity: Dict[str, Any]) -> str:
    """
    Formats a single activity dict into an atomic record string for embedding.
    """
    product = activity.get('product', 'Unknown')
    content = activity.get('content', '').strip()
    timestamp = activity.get('timestamp', 'Unknown')
    return f"Product: {product}\nActivity: {content}\nTime: {timestamp}"

def chunk_activities(activities: List[Dict[str, Any]]) -> List[str]:
    """
    For activities, maintain 1 entry per chunk to keep them atomic and accurately retrievable.
    """
    return [format_activity_chunk(a) for a in activities if a.get('content', '').strip()]
