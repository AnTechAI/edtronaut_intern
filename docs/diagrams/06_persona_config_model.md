# Persona Configuration Model

> Config-driven NPC definition — add new personas without code changes

```mermaid
classDiagram
    class PersonaConfig {
        +str id
        +str name
        +str title
        +str role_summary
        +list personality_traits
        +CommunicationStyle communication_style
        +list business_goals
        +list~HiddenConstraint~ hidden_constraints
        +list knowledge_domains
        +list restricted_knowledge
        +list allowed_tools
        +list~Milestone~ milestones
    }

    class CommunicationStyle {
        +str default_tone
        +str response_length
        +list typical_phrases
        +list banned_phrases
    }

    class HiddenConstraint {
        +str id
        +str trigger
        +str reaction
        +str reason
    }

    class Milestone {
        +int stage
        +str name
        +str description
    }

    PersonaConfig --> CommunicationStyle
    PersonaConfig --> HiddenConstraint
    PersonaConfig --> Milestone
```

## CEO Persona Example (Gucci Group)

```mermaid
mindmap
  root((Marco De Luca<br/>CEO, Gucci Global Group))
    Personality
      Strategic & authoritative
      Impatient with vagueness
      Brand-first mentality
      Data-respecting
      Boundary-strong
    Communication
      Polished, direct, high-context
      2-6 sentences typical
      "Let me be direct…"
      "What does the data tell us?"
      NEVER: "As an AI", "Happy to help"
    Hidden Constraints
      dna_sacred: No one-size-fits-all
      nda_wall: Refuse confidential info
      evidence_required: Demand KPIs
      time_pressure: Enforce brevity
      budget_gate: Require ROI
    Business Goals
      Strengthen brand DNA
      Drive talent mobility
      Demand measurable accountability
    Knowledge
      Group strategy (high-level)
      Brand portfolio & DNA
      Corporate governance
      Competency framework pillars
      RESTRICTED: Board, finance, PII, M&A
    Tools
      KPI Calculator
      A/B Simulator
      Prompt Library
      Portfolio Export
    Milestones (0-5)
      0: Introduction
      1: Goal & Scope
      2: Brand Adaptation
      3: KPI & Measurement
      4: Rollout & Ownership
      5: Wrap-up & Export
```

## Cross-Simulation Scalability

To add a new NPC persona (e.g., CHRO, Regional Manager), only a new config file is needed:

```
app/personas/
├── gucci_ceo.py          ← Current
├── gucci_chro.py          ← New (same structure)
└── regional_manager.py    ← New (same structure)
```

The engine dynamically loads personas from the `PERSONAS` registry in `graph.py`.
