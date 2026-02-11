# High-Level System Architecture

> AI Co-Worker Engine — End-to-end system topology

```mermaid
flowchart TB
    subgraph CLIENT["🖥️ Client Layer"]
        UI["Chat UI<br/>(HTML/JS)"]
    end

    subgraph GATEWAY["🌐 API Gateway (FastAPI)"]
        REST["REST API"]
        AUTH["Auth + Session<br/>Routing"]
        CORS["CORS Middleware"]
    end

    subgraph ENGINE["⚙️ Orchestration Engine (LangGraph)"]
        direction TB
        GRAPH["StateGraph<br/>Compiler"]
        NODES["12-Node<br/>Pipeline"]
    end

    subgraph LLM_SVC["🤖 LLM Service"]
        GEMINI["Gemini 2.0 Flash<br/>(Main + Fast)"]
        OPENAI_COMPAT["OpenAI-Compatible<br/>API Endpoint"]
    end

    subgraph KNOWLEDGE["📚 Knowledge Layer"]
        FAISS["FAISS Index<br/>(Vector DB)"]
        EMBED["Qwen3-Embedding-8B<br/>(Local Embeddings)"]
        KB["Knowledge Base<br/>(Markdown Docs)"]
    end

    subgraph STATE_LAYER["💾 State Management"]
        MEM["In-Memory Store<br/>(Dict)"]
        SESSION["SessionState<br/>(Pydantic Model)"]
    end

    subgraph TOOLS_LAYER["🔧 Simulation Tools"]
        KPI["KPI Calculator"]
        AB["A/B Simulator"]
        PL["Prompt Library"]
        PE["Portfolio Export"]
    end

    subgraph SAFETY_LAYER["🛡️ Safety & Guardrails"]
        PRE["Pre-Check<br/>(Jailbreak/NDA/Off-topic)"]
        POST["Post-Check<br/>(Neutralize/Draft)"]
    end

    subgraph DIRECTOR_LAYER["🎬 Director / Supervisor"]
        DIRECTOR["LLM-Powered<br/>Supervisor Agent"]
        HINT["Hint Injection<br/>(Levels 0-3)"]
    end

    subgraph CONFIG_LAYER["📋 Configuration"]
        PERSONA["Persona Config<br/>(gucci_ceo.py)"]
        PROMPTS["Prompt Templates<br/>(prompts.py)"]
        SETTINGS["Settings<br/>(.env / config.py)"]
    end

    UI --> REST
    REST --> AUTH
    AUTH --> GRAPH
    GRAPH --> NODES

    NODES --> PRE
    NODES --> DIRECTOR
    NODES --> FAISS
    NODES --> KPI
    NODES --> AB
    NODES --> PL
    NODES --> PE
    NODES --> GEMINI
    NODES --> POST

    FAISS --> EMBED
    EMBED --> KB
    GEMINI --> OPENAI_COMPAT

    NODES --> MEM
    MEM --> SESSION

    PERSONA --> NODES
    PROMPTS --> NODES
    SETTINGS --> NODES

    DIRECTOR --> HINT
    HINT --> NODES

    style CLIENT fill:#1a1a2e,stroke:#e94560,color:#fff
    style GATEWAY fill:#16213e,stroke:#0f3460,color:#fff
    style ENGINE fill:#0f3460,stroke:#533483,color:#fff
    style LLM_SVC fill:#533483,stroke:#e94560,color:#fff
    style KNOWLEDGE fill:#1a1a2e,stroke:#e94560,color:#fff
    style STATE_LAYER fill:#16213e,stroke:#0f3460,color:#fff
    style TOOLS_LAYER fill:#0f3460,stroke:#533483,color:#fff
    style SAFETY_LAYER fill:#e94560,stroke:#fff,color:#fff
    style DIRECTOR_LAYER fill:#533483,stroke:#e94560,color:#fff
    style CONFIG_LAYER fill:#16213e,stroke:#0f3460,color:#fff
```

## Component Summary

| Component | Technology | Purpose |
|-----------|-----------|---------|
| Chat UI | HTML/JS (Static) | Learner interaction interface |
| API Gateway | FastAPI | REST endpoints, CORS, session routing |
| Orchestration | LangGraph StateGraph | 12-node message processing pipeline |
| LLM | Gemini 2.0 Flash (via OpenAI-compatible API) | Response generation + analysis |
| Vector DB | FAISS (IndexFlatIP) | Cosine similarity search for RAG |
| Embeddings | Qwen3-Embedding-8B (sentence-transformers) | Local document + query embedding |
| State Store | In-memory Python dict | Session persistence (Redis-ready interface) |
| Safety | Regex pre-check + string post-check | Jailbreak/NDA/wagering guardrails |
| Director | LLM-powered supervisor | Stuck detection + hint injection |
| Tools | Python functions | KPI, A/B, Prompt Library, Portfolio Export |
