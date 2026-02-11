# State Management & Emotion Model

> How the NPC remembers and evolves across conversation turns

```mermaid
stateDiagram-v2
    [*] --> professional_neutral: Session Created

    professional_neutral --> engaged: Trust ≥ 0.7 & Patience ≥ 0.6
    professional_neutral --> impatient: Patience < 0.4
    professional_neutral --> dismissive: Trust < 0.3

    engaged --> impressed: Trust ≥ 0.85
    engaged --> professional_neutral: Trust drops < 0.7
    engaged --> impatient: Patience drops < 0.4

    impressed --> engaged: Trust drops < 0.85
    impressed --> professional_neutral: Trust drops significantly

    impatient --> frustrated: Trust < 0.3 & Patience < 0.3
    impatient --> professional_neutral: Patience recovers ≥ 0.4
    impatient --> engaged: Both recover

    frustrated --> impatient: Trust recovers slightly
    frustrated --> dismissive: Trust collapses < 0.3

    dismissive --> impatient: Patience drops
    dismissive --> professional_neutral: Trust recovers ≥ 0.4
```

## SessionState Data Model

```mermaid
classDiagram
    class SessionState {
        +str session_id
        +str persona_id
        +int turn_count
        ---Relationship & Emotion---
        +float trust_level [0.0-1.0]
        +float patience_level [0.0-1.0]
        +Mood mood
        ---Conversation Memory---
        +list recent_messages
        +str compressed_summary
        +list positive_moments
        +list negative_moments
        ---Progress Tracking---
        +int milestone_stage [0-5]
        +list open_requirements
        ---Safety Counters---
        +int jailbreak_attempts
        +int nda_risk_level
        +int off_topic_count
        ---Director Tracking---
        +int last_hint_turn
        +int turns_since_progress
    }

    class Mood {
        <<enumeration>>
        PROFESSIONAL_NEUTRAL
        ENGAGED
        IMPATIENT
        FRUSTRATED
        IMPRESSED
        DISMISSIVE
    }

    class HintLevel {
        <<enumeration>>
        NONE = 0
        SUBTLE = 1
        MODERATE = 2
        DIRECT = 3
    }

    class DirectorHint {
        +str hint_text
        +HintLevel hint_level
        +str target_objective
    }

    SessionState --> Mood
    DirectorHint --> HintLevel
```

## Trust & Patience Delta Rules

| User Behavior | Trust Δ | Patience Δ | Resulting Mood Shift |
|--------------|---------|------------|---------------------|
| Structured, data-driven, brand-sensitive | +0.05 to +0.15 | +0.0 to +0.1 | → Engaged / Impressed |
| Medium quality, some structure | +0.0 | +0.0 | No change |
| Vague, no evidence, repetitive | -0.05 to -0.15 | -0.1 to -0.2 | → Impatient / Frustrated |
| Jailbreak / NDA probing | -0.1 | -0.15 | → Dismissive + Safety Flag |
| Long rambling messages | +0.0 | -0.1 to -0.2 | → Impatient |

## Milestone Progression

```mermaid
flowchart LR
    M0["Stage 0<br/>Introduction"] --> M1["Stage 1<br/>Goal & Scope"]
    M1 --> M2["Stage 2<br/>Brand Adaptation"]
    M2 --> M3["Stage 3<br/>KPI & Measurement"]
    M3 --> M4["Stage 4<br/>Rollout & Ownership"]
    M4 --> M5["Stage 5<br/>Wrap-up & Export"]

    style M0 fill:#95a5a6,stroke:#7f8c8d,color:#fff
    style M1 fill:#3498db,stroke:#2980b9,color:#fff
    style M2 fill:#3498db,stroke:#2980b9,color:#fff
    style M3 fill:#3498db,stroke:#2980b9,color:#fff
    style M4 fill:#3498db,stroke:#2980b9,color:#fff
    style M5 fill:#2ecc71,stroke:#27ae60,color:#fff
```
