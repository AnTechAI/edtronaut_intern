"""RAG retrieval layer using FAISS + sentence-transformers for simulation knowledge.

Loads markdown documents from the knowledge_base directory, splits them
into chunks, embeds them with Qwen3-Embedding-8B locally, and provides
a simple retrieve() function. Falls back gracefully if no documents are found.
"""

from __future__ import annotations

import os
import logging

import numpy as np

from app.config import settings

logger = logging.getLogger(__name__)

# Lazy-loaded globals
_index = None          # FAISS index
_chunks: list[str] = []
_metadatas: list[dict] = []
_embedder = None       # SentenceTransformer instance
_initialized = False


def _get_embedder():
    """Lazy-load the SentenceTransformer model."""
    global _embedder
    if _embedder is None:
        from sentence_transformers import SentenceTransformer
        logger.info(f"Loading embedding model: {settings.EMBEDDING_MODEL}")
        _embedder = SentenceTransformer(settings.EMBEDDING_MODEL)
        logger.info("Embedding model loaded.")
    return _embedder


def _initialize():
    """Build the FAISS index from knowledge_base documents (called once)."""
    global _index, _chunks, _metadatas, _initialized

    if _initialized:
        return

    kb_dir = settings.KNOWLEDGE_BASE_DIR
    if not os.path.isdir(kb_dir):
        logger.warning(f"Knowledge base directory '{kb_dir}' not found. RAG disabled.")
        _initialized = True
        return

    # Collect all .md and .txt files
    docs_text: list[str] = []
    metadata_list: list[dict] = []

    for fname in os.listdir(kb_dir):
        if fname.endswith((".md", ".txt")):
            fpath = os.path.join(kb_dir, fname)
            with open(fpath, "r", encoding="utf-8") as f:
                text = f.read()
            chunks = _split_text(text, settings.RAG_CHUNK_SIZE, settings.RAG_CHUNK_OVERLAP)
            for chunk in chunks:
                docs_text.append(chunk)
                metadata_list.append({"source": fname})

    if not docs_text:
        logger.warning("No documents found in knowledge base. RAG disabled.")
        _initialized = True
        return

    try:
        import faiss

        embedder = _get_embedder()
        embeddings = embedder.encode(docs_text, normalize_embeddings=True)
        embeddings = np.array(embeddings, dtype=np.float32)

        # Build FAISS index (inner product on normalized vectors = cosine similarity)
        dim = embeddings.shape[1]
        _index = faiss.IndexFlatIP(dim)
        _index.add(embeddings)

        _chunks = docs_text
        _metadatas = metadata_list
        logger.info(f"FAISS index built with {len(docs_text)} chunks (dim={dim}).")
    except Exception as e:
        logger.error(f"Failed to initialize FAISS: {e}. RAG disabled.")

    _initialized = True


def _split_text(text: str, chunk_size: int, overlap: int) -> list[str]:
    """Split text into overlapping chunks by paragraphs or size."""
    paragraphs = text.split("\n\n")
    chunks: list[str] = []
    current = ""

    for para in paragraphs:
        para = para.strip()
        if not para:
            continue
        if len(current) + len(para) < chunk_size:
            current = current + "\n\n" + para if current else para
        else:
            if current:
                chunks.append(current)
            current = para

    if current:
        chunks.append(current)

    return chunks if chunks else [text[:chunk_size]]


def retrieve(query: str, top_k: int | None = None) -> list[dict]:
    """Retrieve relevant chunks from the knowledge base.

    Returns list of {"content": str, "source": str, "score": float}.
    Returns empty list if RAG is not available.
    """
    _initialize()

    if _index is None or not _chunks:
        return []

    k = min(top_k or settings.RAG_TOP_K, len(_chunks))
    try:
        embedder = _get_embedder()
        query_vec = embedder.encode([query], normalize_embeddings=True)
        query_vec = np.array(query_vec, dtype=np.float32)

        scores, indices = _index.search(query_vec, k)
        results = []
        for score, idx in zip(scores[0], indices[0]):
            if idx < 0:
                continue
            results.append({
                "content": _chunks[idx],
                "source": _metadatas[idx].get("source", "unknown"),
                "score": round(float(score), 3),
            })
        return results
    except Exception as e:
        logger.error(f"RAG retrieval failed: {e}")
        return []
