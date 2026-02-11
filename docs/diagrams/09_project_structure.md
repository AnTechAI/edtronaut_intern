# Project Structure & File Map

> Folder structure with file sizes, line counts, and responsibilities

```mermaid
flowchart TD
    ROOT["edtrounant-intern/"] --> APP["app/"]
    ROOT --> DOCS["docs/"]
    ROOT --> KB["knowledge_base/"]
    ROOT --> CONF[".env / requirements.txt"]

    APP --> MAIN["main.py (145L)<br/>FastAPI endpoints"]
    APP --> CONFIG["config.py (41L)<br/>Settings from .env"]
    APP --> MODELS["models.py (107L)<br/>Pydantic models"]
    APP --> PROMPTS["prompts.py (193L)<br/>Prompt templates"]
    APP --> PERSONAS["personas/"]
    APP --> ENGINE["engine/"]
    APP --> STATIC["static/"]

    PERSONAS --> CEO["gucci_ceo.py (116L)<br/>CEO persona config"]

    ENGINE --> GRAPH["graph.py (472L)<br/>LangGraph 12-node pipeline"]
    ENGINE --> DIRECT["director.py (98L)<br/>Supervisor agent"]
    ENGINE --> SAFE["safety.py (97L)<br/>Pre/post guardrails"]
    ENGINE --> RAG["rag.py (145L)<br/>FAISS retrieval"]
    ENGINE --> TOOLS["tools.py (139L)<br/>Simulation tools"]
    ENGINE --> LLM_MOD["llm.py (65L)<br/>Gemini client"]
    ENGINE --> STATE["state.py (44L)<br/>In-memory store"]

    DOCS --> DESC["description.md<br/>Assignment spec"]
    DOCS --> DESIGN["ceo_gucci_ncp_design.md<br/>CEO design doc"]
    DOCS --> DIAG["diagrams/<br/>Architecture diagrams"]

    KB --> SIM["gucci_simulation.md (160L)<br/>RAG knowledge base"]

    STATIC --> HTML["index.html<br/>Chat UI"]

    style ROOT fill:#2c3e50,stroke:#ecf0f1,color:#fff
    style APP fill:#3498db,stroke:#2980b9,color:#fff
    style ENGINE fill:#e74c3c,stroke:#c0392b,color:#fff
    style GRAPH fill:#e74c3c,stroke:#c0392b,color:#fff
    style PERSONAS fill:#9b59b6,stroke:#8e44ad,color:#fff
    style DOCS fill:#2ecc71,stroke:#27ae60,color:#fff
    style KB fill:#1abc9c,stroke:#16a085,color:#fff
```

## File Statistics

| File | Lines | Bytes | Primary Responsibility |
|------|-------|-------|----------------------|
| `app/main.py` | 145 | 4,530 | FastAPI REST endpoints, session/chat routing |
| `app/config.py` | 41 | 1,362 | Environment settings (LLM, RAG, Director) |
| `app/models.py` | 107 | 3,101 | Pydantic data models (SessionState, ChatResponse) |
| `app/prompts.py` | 193 | 7,971 | System prompt template + analysis/director prompts |
| `app/personas/gucci_ceo.py` | 116 | 5,994 | CEO persona config (personality, constraints, milestones) |
| `app/engine/graph.py` | 472 | 17,889 | LangGraph orchestration — 12 nodes + routing |
| `app/engine/director.py` | 98 | 3,679 | LLM-powered supervisor agent for stuck detection |
| `app/engine/safety.py` | 97 | 3,019 | Pre-check (regex) + post-check (string) guardrails |
| `app/engine/rag.py` | 145 | 4,638 | FAISS index + Qwen3 embeddings + retrieval |
| `app/engine/tools.py` | 139 | 5,938 | KPI, A/B, Prompt Library, Portfolio Export |
| `app/engine/llm.py` | 65 | 1,962 | OpenAI-compatible client for Gemini with retries |
| `app/engine/state.py` | 44 | 1,303 | In-memory session store (Redis-ready interface) |
| `knowledge_base/gucci_simulation.md` | 160 | 6,662 | Business knowledge for RAG chunking |
| **Total** | **~1,822** | **~68,047** | |
