# Comprehensive Request Flow — UI to Response

> When does each component fire? Simple decision tree.

```mermaid
flowchart TD
    USER(["👤 User Message"]) --> SAFETY["�️ Safety Pre-Check<br/>(regex, no LLM)"]

    SAFETY --> IS_THREAT{"Jailbreak<br/>or NDA?"}

    IS_THREAT -->|"Yes"| REFUSE["� REFUSE PATH<br/>❌ No RAG, No Tools<br/>🤖 LLM: refuse in-character"]

    IS_THREAT -->|"No"| ANALYSIS["🤖 LLM Call #1<br/>Analyze intent, quality,<br/>needs_rag, needs_tool"]

    ANALYSIS --> DIRECTOR{"Director:<br/>cooldown ok<br/>& turn > 1?"}
    DIRECTOR -->|"Yes"| DIR_LLM["🤖 LLM Call #2<br/>🎬 Stuck detection + hint"]
    DIRECTOR -->|"No"| ROUTER
    DIR_LLM --> ROUTER

    ROUTER{"Route by<br/>intent?"}

    ROUTER -->|"greeting /<br/>smalltalk"| FAST["🟢 FAST PATH<br/>❌ No RAG, No Tools<br/>🤖 LLM: quick reply (fast model)"]

    ROUTER -->|"business"| RAG_CHECK{"needs_rag?"}

    RAG_CHECK -->|"Yes"| RAG["📚 RAG<br/>FAISS top-3 retrieval"]
    RAG_CHECK -->|"No"| TOOL_CHECK

    RAG --> TOOL_CHECK{"needs_tool?"}

    TOOL_CHECK -->|"Yes"| TOOL["🔧 Tool Exec<br/>KPI / A·B / Prompt / Export"]
    TOOL_CHECK -->|"No"| BIZ_LLM

    TOOL --> BIZ_LLM["� BUSINESS PATH<br/>🤖 LLM Call #3<br/>Full response (main model)"]

    REFUSE --> POST
    FAST --> POST
    BIZ_LLM --> POST

    POST["🛡️ Post-Safety<br/>(strip banned phrases)"] --> SAVE["💾 Save State & Return"]

    SAVE --> RESP(["✅ ChatResponse"])

    style REFUSE fill:#c0392b,stroke:#e74c3c,color:#fff
    style FAST fill:#27ae60,stroke:#2ecc71,color:#fff
    style BIZ_LLM fill:#2980b9,stroke:#3498db,color:#fff
    style RAG fill:#16a085,stroke:#1abc9c,color:#fff
    style TOOL fill:#d35400,stroke:#e67e22,color:#fff
    style ANALYSIS fill:#8e44ad,stroke:#9b59b6,color:#fff
    style DIR_LLM fill:#8e44ad,stroke:#9b59b6,color:#fff
```

---

## Quick Reference

| Path | RAG? | Tools? | LLM Calls | When |
|------|------|--------|-----------|------|
| � **Refuse** | ❌ | ❌ | 1–2 | Jailbreak or NDA detected |
| 🟢 **Fast** | ❌ | ❌ | 2–3 | Greeting or smalltalk |
| 🔵 **Business** | ✅ if `needs_rag` | ✅ if `needs_tool` | 2–3 | Proposals, questions, clarifications |

## Cache Points

| Cached Item | Saves |
|-------------|-------|
| Persona config & prompt template | Re-parsing every call |
| FAISS index & embedding model | Re-building on each query |
| Session state (in-memory dict) | DB round-trip |
| Director cooldown (3-turn skip) | 1 LLM call |
| Compiled LangGraph | Graph re-compilation |
