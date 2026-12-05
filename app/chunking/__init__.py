"""Document chunking examples. Specifically semantic chunking
Semantic chunk as primary
Recursive chunk as fallback

If chunk size is too large in semantic, it causes
    - More noise
    - Less focused embeddings
    - Reduced retrieval precision
So we fall back to recursive
"""
