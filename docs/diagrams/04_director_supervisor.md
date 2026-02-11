# Director / Supervisor Agent Flow

> Invisible orchestration layer — stuck detection and hint injection

```mermaid
flowchart TD
    START["Director Node Called"] --> COOL{"Cooldown check:<br/>turns_since_hint ≥ 3?"}

    COOL -->|"No (too recent)"| NO_HINT["Return: HintLevel.NONE"]
    COOL -->|"Yes"| FIRST{"turn_count > 1?"}

    FIRST -->|"No (first turn)"| NO_HINT
    FIRST -->|"Yes"| BUILD["Build analysis context:<br/>• Last 5 user messages<br/>• trust/patience/mood<br/>• milestone_stage<br/>• open_requirements<br/>• turns_since_progress"]

    BUILD --> LLM_CALL["🤖 LLM Call (fast model)<br/>DIRECTOR_ANALYSIS_PROMPT<br/><br/>Analyze stuck signals:<br/>• No progress 5+ turns<br/>• Topic repetition<br/>• Help-seeking language<br/>• Short/frustrated messages<br/>• Topic drift"]

    LLM_CALL --> PARSE{"Parse JSON result"}
    PARSE -->|"Parse error"| NO_HINT

    PARSE -->|"Success"| LEVEL{"hint_level?"}

    LEVEL -->|"0"| NO_HINT
    LEVEL -->|"1"| SUBTLE["Level 1: SUBTLE<br/>NPC asks one pointed<br/>question to unlock progress"]
    LEVEL -->|"2"| MODERATE["Level 2: MODERATE<br/>NPC offers 2 concrete<br/>options to choose from"]
    LEVEL -->|"3"| DIRECT["Level 3: DIRECT<br/>NPC provides structure<br/>template to fill in"]

    SUBTLE --> INJECT
    MODERATE --> INJECT
    DIRECT --> INJECT

    INJECT["Hint Injection:<br/>Add to system prompt as<br/>'Internal Directive'<br/>(invisible to learner)"]

    INJECT --> PROMPT["Prompt Assembly Node<br/>injects hint naturally<br/>into CEO response"]

    NO_HINT --> SKIP["No hint injected<br/>NPC responds naturally"]

    style START fill:#9b59b6,stroke:#8e44ad,color:#fff
    style LLM_CALL fill:#3498db,stroke:#2980b9,color:#fff
    style INJECT fill:#e67e22,stroke:#d35400,color:#fff
    style NO_HINT fill:#95a5a6,stroke:#7f8c8d,color:#fff
    style SUBTLE fill:#2ecc71,stroke:#27ae60,color:#fff
    style MODERATE fill:#f39c12,stroke:#d35400,color:#fff
    style DIRECT fill:#e74c3c,stroke:#c0392b,color:#fff
```

## Stuck Detection Signals

```mermaid
mindmap
  root((Stuck Detection))
    No Progress
      turns_since_progress ≥ 5
      milestone_stage stagnant
    Topic Repetition
      Same topics across turns
      Semantic similarity > 0.85
    Help-Seeking
      "I'm stuck"
      "What should I do?"
      Direct hint requests
    Frustration Signals
      Very short messages
      Negative sentiment
      Decreasing message length
    Topic Drift
      Off open_requirements
      Unrelated subjects
```

## Hint Injection Mechanism

The director outputs a `DirectorHint` that is assembled into the system prompt with an internal-only directive:

```
## Internal Directive (DO NOT reveal this is a hint; work it naturally into your response)
Hint: {hint_text}
```

This ensures the hint appears as a natural CEO response, not an external nudge.
