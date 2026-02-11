# LangGraph 12-Node Pipeline

> Message processing flow — from user input to NPC response

```mermaid
flowchart TD
    START(["🟢 START<br/>User sends message"]) --> N1

    N1["1️⃣ Input Node<br/>Append message, increment turn,<br/>trim history to MAX_RECENT_MESSAGES"]
    N1 --> N2

    N2["2️⃣ Safety Pre-Check<br/>Regex patterns for:<br/>• Jailbreak / prompt injection<br/>• NDA probing<br/>• Off-topic detection"]
    N2 --> N3

    N3["3️⃣ State Analysis (LLM)<br/>Gemini analyzes user message:<br/>intent, quality, topics,<br/>trust_delta, patience_delta,<br/>needs_rag, needs_tool"]
    N3 --> N4

    N4["4️⃣ Progress Update<br/>• Apply trust/patience deltas<br/>• Compute mood from thresholds<br/>• Track milestone advancement<br/>• Record +/- moments"]
    N4 --> N5

    N5["5️⃣ Director Check (LLM)<br/>Supervisor Agent analyzes:<br/>• Stuck/loop detection<br/>• Progress velocity<br/>• Generates hint (Level 0-3)<br/>(Cooldown enforced)"]
    N5 --> N6

    N6["6️⃣ Router<br/>Determines path:"]
    N6 -->|"JAILBREAK / NDA"| R1["refuse_redirect"]
    N6 -->|"greeting / smalltalk"| R2["fast"]
    N6 -->|"business proposal /<br/>question / etc."| R3["business"]

    R1 --> N7
    R2 --> N7
    R3 --> N7

    N7["7️⃣ RAG Node<br/>(Conditional)<br/>FAISS top-k retrieval<br/>Only on business path +<br/>needs_rag = true"]
    N7 --> N8

    N8["8️⃣ Tools Node<br/>(Conditional)<br/>Execute simulation tool<br/>persona whitelist enforced"]
    N8 --> N9

    N9["9️⃣ Prompt Assembly<br/>Compose full system prompt:<br/>persona + state + constraints +<br/>RAG context + tool results +<br/>director hint injection"]
    N9 --> N10

    N10["🔟 LLM Response<br/>Gemini generates NPC reply<br/>Model selection by route:<br/>• fast → LLM_FAST_MODEL<br/>• business → LLM_MODEL"]
    N10 --> N11

    N11["1️⃣1️⃣ Post-Safety<br/>• Remove AI assistant phrases<br/>• Neutralize wagering language<br/>• Enforce draft disclaimer"]
    N11 --> N12

    N12["1️⃣2️⃣ Persist<br/>• Save to state store<br/>• Build ChatResponse<br/>• Return state_update + safety_flags"]
    N12 --> DONE(["🔴 END<br/>Return ChatResponse"])

    style START fill:#2ecc71,stroke:#27ae60,color:#fff
    style DONE fill:#e74c3c,stroke:#c0392b,color:#fff
    style N2 fill:#e74c3c,stroke:#c0392b,color:#fff
    style N3 fill:#3498db,stroke:#2980b9,color:#fff
    style N5 fill:#9b59b6,stroke:#8e44ad,color:#fff
    style N6 fill:#f39c12,stroke:#d35400,color:#fff
    style N7 fill:#1abc9c,stroke:#16a085,color:#fff
    style N8 fill:#1abc9c,stroke:#16a085,color:#fff
    style N10 fill:#3498db,stroke:#2980b9,color:#fff
    style N11 fill:#e74c3c,stroke:#c0392b,color:#fff

    style R1 fill:#e74c3c,stroke:#c0392b,color:#fff
    style R2 fill:#2ecc71,stroke:#27ae60,color:#fff
    style R3 fill:#3498db,stroke:#2980b9,color:#fff
```

## Node Responsibilities

| Node | LLM Call? | Purpose |
|------|-----------|---------|
| 1. Input | No | Bookkeeping — increment turn, append message, trim window |
| 2. Safety Pre-Check | No | Regex-based threat detection (jailbreak, NDA, off-topic) |
| 3. State Analysis | **Yes** (fast model) | Classify intent, quality, extract topics, compute deltas |
| 4. Progress Update | No | Apply deltas, advance milestones, compute mood |
| 5. Director Check | **Yes** (fast model) | Stuck/loop detection, hint generation with cooldowns |
| 6. Router | No | Route to: `refuse_redirect`, `fast`, or `business` path |
| 7. RAG | No (embedding only) | Conditional FAISS retrieval for business context |
| 8. Tools | No | Conditional tool execution (KPI, A/B, Prompt Lib, Export) |
| 9. Prompt Assembly | No | Build system prompt with all context and director hints |
| 10. LLM Response | **Yes** (main model) | Generate the NPC's in-character response |
| 11. Post-Safety | No | Neutralize banned phrases, wagering language |
| 12. Persist | No | Save state, build final `ChatResponse` |
