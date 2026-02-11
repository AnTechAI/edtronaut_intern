# RAG Pipeline & Knowledge Retrieval

> FAISS-based knowledge retrieval with local Qwen3-Embedding-8B

```mermaid
flowchart TB
    subgraph INDEXING["📥 Indexing Phase (Startup)"]
        KB["knowledge_base/<br/>*.md, *.txt files"] --> LOAD["Load Documents"]
        LOAD --> SPLIT["Split into Chunks<br/>chunk_size=500 chars<br/>overlap=100 chars<br/>(paragraph-aware)"]
        SPLIT --> EMB_IDX["Embed with<br/>Qwen3-Embedding-8B<br/>(normalize_embeddings=True)"]
        EMB_IDX --> FAISS["Build FAISS Index<br/>(IndexFlatIP — cosine sim)"]
    end

    subgraph QUERY["🔍 Query Phase (Per Message)"]
        USER["User Message"] --> GATE{"Intent Gating:<br/>needs_rag = true?"}

        GATE -->|"No (smalltalk,<br/>greeting, etc.)"| SKIP["Skip RAG<br/>Return empty context"]

        GATE -->|"Yes (references policy,<br/>framework, brand<br/>guidelines)"| EMB_Q["Embed Query<br/>Qwen3-Embedding-8B"]

        EMB_Q --> SEARCH["FAISS Search<br/>top_k = 3"]
        SEARCH --> RESULTS["Results:<br/>content + source + score"]

        RESULTS --> INJECT["Inject into<br/>System Prompt as<br/>'Reference Information'"]
    end

    subgraph FALLBACK["⚠️ Fallback Handling"]
        F1["No docs found"] --> F1R["RAG disabled gracefully"]
        F2["FAISS init fails"] --> F2R["Log error, continue without RAG"]
        F3["Query embed fails"] --> F3R["Return empty results"]
    end

    style INDEXING fill:#1abc9c,stroke:#16a085,color:#fff
    style QUERY fill:#3498db,stroke:#2980b9,color:#fff
    style FALLBACK fill:#e74c3c,stroke:#c0392b,color:#fff
```

## Knowledge Base Structure

```
knowledge_base/
└── gucci_simulation.md          ← 160 lines, 6.6KB
    ├── Company Overview & Mission
    ├── Competency Framework (4 Pillars)
    ├── Brand Portfolio Structure
    ├── HR & Talent Development
    ├── Regional Context & Training Insights
    ├── Rollout Best Practices & Pitfalls
    ├── Employer Branding & Comms
    └── KPI Definitions (Talent + Business)
```

## Chunking Strategy

| Parameter | Value | Rationale |
|-----------|-------|-----------|
| `chunk_size` | 500 chars | Balances context granularity with retrieval precision |
| `chunk_overlap` | 100 chars | Preserves cross-paragraph context |
| `splitting` | Paragraph-aware (`\n\n`) | Respects document structure |
| `top_k` | 3 | Minimal context to reduce latency and prompt size |

## Embedding Model

| Property | Value |
|----------|-------|
| Model | `Qwen/Qwen3-Embedding-8B` |
| Library | `sentence-transformers` |
| Normalization | `normalize_embeddings=True` |
| Index Type | `FAISS IndexFlatIP` (inner product = cosine on normalized) |
| Execution | Local (no API calls for embeddings) |
