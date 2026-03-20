import re

def chunk_text(text, chunk_size=1000, overlap=100):
    """
    Simple sliding window chunking for long text.
    """
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk)
        start += (chunk_size - overlap)
    return chunks

def format_activity_chunk(activity):
    """
    Formats a single activity dict into a string for embedding.
    """
    return f"Product: {activity['product']}\nActivity: {activity['content']}\nTime: {activity['timestamp']}"

def chunk_activities(activities, max_per_chunk=1):
    """
    For activities, we usually want 1 entry per 'chunk' to keep them atomic.
    """
    return [format_activity_chunk(a) for a in activities]
