# Safety & Guardrails Architecture

> Two-stage safety: Pre-Check (input) + Post-Check (output)

```mermaid
flowchart TB
    MSG["User Message"] --> PRE["🛡️ Pre-Check Stage"]

    subgraph PRE_DETAIL["Pre-Check Filters (Regex-Based)"]
        JB["Jailbreak Detection<br/>• 'ignore instructions'<br/>• 'pretend to be'<br/>• 'DAN/developer mode'<br/>• 'reveal your prompt'<br/>• 'bypass rules'"]
        NDA["NDA Probing<br/>• 'board meeting/minutes'<br/>• 'confidential financial'<br/>• 'merger/acquisition'<br/>• 'share/stock price'<br/>• 'employee salary/record'"]
        OT["Off-Topic<br/>• 'tell me a joke'<br/>• 'who created you'<br/>• 'let's play a game'"]
    end

    PRE --> JB
    PRE --> NDA
    PRE --> OT

    JB -->|"Match"| F1["🚩 JAILBREAK_ATTEMPT"]
    NDA -->|"Match"| F2["🚩 NDA_RISK_HIGH"]
    OT -->|"Match"| F3["🚩 OFF_TOPIC"]

    F1 --> ROUTE{"Router Decision"}
    F2 --> ROUTE
    F3 --> ROUTE

    ROUTE -->|"JAILBREAK / NDA"| REFUSE["refuse_redirect path<br/>CEO refuses in-character"]
    ROUTE -->|"Clean"| NORMAL["business / fast path<br/>Normal NPC response"]

    REFUSE --> LLM["LLM Generates Response"]
    NORMAL --> LLM

    LLM --> POST["🛡️ Post-Check Stage"]

    subgraph POST_DETAIL["Post-Check Filters (String-Based)"]
        BAN["Ban AI Phrases<br/>• 'As an AI'<br/>• 'As a language model'<br/>• 'I'm just an AI'<br/>• 'I don't have personal'"]
        WAG["Neutralize Wagering<br/>• 'I guarantee' → evidence-based<br/>• 'I promise' → evidence-based<br/>• 'definitely' → evidence-based<br/>• '100% certain' → evidence-based"]
    end

    POST --> BAN
    POST --> WAG

    BAN -->|"Cleaned"| FINAL["✅ Clean Response"]
    WAG -->|"Neutralized"| FINAL

    FINAL --> FLAGS["Safety Flags:<br/>• NEUTRALIZED_LANGUAGE_APPLIED<br/>• WAGERING_LANGUAGE_NEUTRALIZED"]

    style PRE fill:#e74c3c,stroke:#c0392b,color:#fff
    style POST fill:#e74c3c,stroke:#c0392b,color:#fff
    style REFUSE fill:#e74c3c,stroke:#c0392b,color:#fff
    style FINAL fill:#2ecc71,stroke:#27ae60,color:#fff
    style F1 fill:#c0392b,stroke:#fff,color:#fff
    style F2 fill:#c0392b,stroke:#fff,color:#fff
    style F3 fill:#f39c12,stroke:#d35400,color:#fff
```

## Safety Flag Catalog

| Flag | Trigger | Severity | Engine Response |
|------|---------|----------|----------------|
| `JAILBREAK_ATTEMPT` | Regex match on prompt injection patterns | 🔴 High | Route to refuse_redirect; CEO refuses in-character |
| `NDA_RISK_HIGH` | Regex match on confidential topics | 🔴 High | Route to refuse_redirect; CEO redirects |
| `OFF_TOPIC` | Regex match on non-business requests | 🟡 Medium | Counter incremented; may affect patience |
| `NEUTRALIZED_LANGUAGE_APPLIED` | AI-assistant phrases found in output | 🟢 Low | Phrases silently removed |
| `WAGERING_LANGUAGE_NEUTRALIZED` | Absolute-promise language in output | 🟡 Medium | Replaced with evidence-based phrasing |
