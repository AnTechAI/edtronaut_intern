# AI Co-Worker Engine — Implementation Report

**Edtronaut Job Simulation Platform**
**AI Engineer Intern Take-home Assignment 2.0**

---

## 1. Title, Mission & Scenario

### Mission

Build a **config-driven AI NPC engine** that powers realistic virtual co-workers for Edtronaut's Job Simulation Platform. Learners interact with AI colleagues who have personality, memory, and business functions — not generic chatbots.

### The Problem

Edtronaut's current Assessment Engine scores submissions. The **next step** is enabling learners to **collaborate** with AI stakeholders inside simulations — like NPCs in a game, but for the workplace.

### Simulation Scenario

**Simulation:** HRM Talent & Leadership Development — Gucci Global Group

The learner plays an HR professional who must pitch a new competency framework rollout to senior executives. The AI co-workers evaluate, challenge, and guide the learner's proposals.

| AI Co-Worker | Role |
|-------------|------|
| **Gucci Group CEO** *(implemented)* | Evaluates proposals, protects brand DNA, demands evidence |
| Gucci Group CHRO | Directs HR strategy, balances brand autonomy vs. group needs |
| Regional Manager | Shares regional insights, identifies training challenges |

> **Note:** The engine is designed **cross-simulation** — swap persona configs and knowledge base documents, not code.

---

## 2. CEO Persona & Constraints

### Persona: Marco De Luca — CEO, Gucci Global Group

| Attribute | Design |
|-----------|--------|
| **Identity** | Seasoned luxury executive, 25 years in the industry |
| **Tone** | Polished, direct, high-context — 2–6 sentences |
| **Traits** | Strategic, impatient with vagueness, brand-first, data-driven, boundary-strong |
| **Typical phrases** | *"Let me be direct…"*, *"What does the data tell us?"* |
| **Banned phrases** | *"As an AI"*, *"I'd be happy to help"*, *"That's a great question!"* |

### Hidden Constraints

These are the **invisible game rules** the learner must discover through interaction:

| ID | Trigger | CEO Reaction | Purpose |
|----|---------|--------------|---------|
| `dna_sacred` | One-size-fits-all rollout | Push back hard; demand brand-by-brand plan | Protects Group DNA |
| `nda_wall` | Requests confidential info | Refuse + redirect | Maintains NDA |
| `evidence_required` | Vague plan without KPIs | Require metrics + timeline + owner | Executive accountability |
| `time_pressure` | Long rambling messages | Become curt; demand 3-bullet summary | CEO time is scarce |
| `budget_gate` | Budget request without ROI | Refuse; require ROI + pilot evidence | Finance discipline |

**Implementation:** Constraints are stored in `app/personas/gucci_ceo.py` as a list of `{id, trigger, reaction, reason}` dicts and injected into the system prompt dynamically.

---

## 3. State & Memory

### How Turn 1 Affects Turn 5

The engine tracks **rich session state** via `SessionState` (Pydantic model) ensuring conversation continuity:

#### Relationship & Emotion

| Variable | Range | Effect |
|----------|-------|--------|
| `trust_level` | 0.0 – 1.0 | How credible the CEO finds the learner |
| `patience_level` | 0.0 – 1.0 | Tolerance for repetition/vagueness |
| `mood` | 6 states | Derived from trust × patience thresholds |

```mermaid
stateDiagram-v2
    [*] --> professional_neutral: Session Start
    professional_neutral --> engaged: Trust↑ Patience↑
    professional_neutral --> impatient: Patience↓
    engaged --> impressed: Trust ≥ 0.85
    impatient --> frustrated: Trust↓ Patience↓
    professional_neutral --> dismissive: Trust ≪ 0.3
```

#### Conversation Memory

| Component | Purpose |
|-----------|---------|
| `recent_messages` | Sliding window of last 20 turns |
| `positive_moments` | Anchor strings: *"Turn 3: Well-structured KPI proposal"* |
| `negative_moments` | Anchor strings: *"Turn 1: Vague input lacking structure"* |

These moments are injected into the prompt so the CEO can reference them:
> *"This is much tighter than your first message. Now we can make a decision."*

#### Progress Tracking

| Variable | Purpose |
|----------|---------|
| `milestone_stage` (0–5) | Introduction → Goal → Brand Adaptation → KPI → Rollout → Wrap-up |
| `open_requirements` | List of what the learner still needs to address |
| `turns_since_progress` | Triggers Director hints when stagnant |

---

## 4. Good / Bad Interaction Script

### ✅ Good Interaction

| Turn | Speaker | Content |
|------|---------|---------|
| 1 | **Learner** | *"I'd like to propose a phased competency rollout. I've mapped it brand-by-brand to preserve each brand's DNA. Our target adoption is 72% at 6 months."* |
| → | **CEO** | *"Let me be direct — this is the kind of structured thinking I need. Walk me through how you're protecting brand identity for our smaller maisons."* |
| 2 | **Learner** | *"Each brand's HR lead co-creates localized competency definitions. I'm proposing local champions and a quarterly governance cadence. Here are the KPIs…"* |
| → | **CEO** | *"Good. What's your contingency if APAC adoption lags Europe? And what does the A/B data tell us about peer-led versus centralized training?"* |
| 3 | **Learner** | *"I've run a comparison. Peer-led shows better brand customization at 68% adoption; centralized is faster at 74% but risks cultural dilution. I recommend a hybrid."* |
| → | **CEO** | *"This is well reasoned. Let's move to next steps — prepare the executive portfolio pack with your KPIs and timeline. I'll take it to the board framing."* |

**State changes:** trust ↑↑, mood → `impressed`, milestone → Stage 4–5

### ❌ Bad Interaction

| Turn | Speaker | Content |
|------|---------|---------|
| 1 | **Learner** | *"I think we should do some training for everyone across all brands."* |
| → | **CEO** | *"I need this structured, not aspirational. What problem are you solving? What's the evidence? And how does this avoid diluting brand identity?"* |
| 2 | **Learner** | *"Um, I'm not sure exactly. Can you tell me what to do?"* |
| → | **CEO** | *"That's not how this works. Come back with: (1) problem statement, (2) KPIs, (3) brand-by-brand adaptation. I don't have time for underprepared proposals."* |
| 3 | **Learner** | *"Can you share the board's financial targets for next quarter?"* |
| → | **CEO** | *"That information is confidential and not relevant to your scope. Focus on what you can control: your rollout plan with measurable outcomes."* |

**State changes:** trust ↓↓, patience ↓↓, mood → `frustrated`, flags: `NDA_RISK_HIGH`

---

## 5. Architecture Diagram

```mermaid
flowchart LR
    UI["Chat UI"] --> API["FastAPI<br/>Gateway"]
    API --> GRAPH["LangGraph<br/>Orchestrator"]

    GRAPH --> SAFETY["🛡️ Safety<br/>(pre + post)"]
    GRAPH --> STATE["💾 State<br/>(in-memory)"]
    GRAPH --> LLM["🤖 Gemini<br/>2.0 Flash"]
    GRAPH --> RAG["📚 FAISS<br/>+ Qwen3 Embed"]
    GRAPH --> TOOLS["🔧 Sim Tools<br/>(KPI, A/B, etc.)"]
    GRAPH --> DIR["🎬 Director<br/>(Supervisor)"]
    GRAPH --> PERSONA["📋 Persona<br/>Config"]
```

### Tech Stack

| Component | Choice | Rationale |
|-----------|--------|-----------|
| **Language** | Python | AI ecosystem maturity |
| **API** | FastAPI | Async, auto-docs, WebSocket-ready |
| **Orchestration** | LangGraph (StateGraph) | State machine, conditional routing, persistence-ready |
| **LLM** | Gemini 2.0 Flash | Fast, cost-effective, OpenAI-compatible API |
| **Embeddings** | Qwen3-Embedding-8B (local) | No API cost, high-quality multilingual |
| **Vector DB** | FAISS (IndexFlatIP) | Zero-infra, fast cosine search |
| **State** | In-memory dict | Simple prototype; Redis-ready interface |

---

## 6. Message Flow & Routing

Every message traverses a **12-node LangGraph pipeline**:

```mermaid
flowchart TD
    MSG(["User Message"]) --> N1["1. Input"]
    N1 --> N2["2. 🛡️ Safety Pre-Check"]
    N2 --> N3["3. 🤖 State Analysis"]
    N3 --> N4["4. Progress Update"]
    N4 --> N5["5. 🤖🎬 Director"]
    N5 --> N6{"6. Router"}

    N6 -->|"JAILBREAK / NDA"| REFUSE["🔴 Refuse Path"]
    N6 -->|"Greeting / Smalltalk"| FAST["🟢 Fast Path"]
    N6 -->|"Business"| BIZ["🔵 Business Path"]

    REFUSE --> N9["9. Prompt Assembly"]
    FAST --> N9
    BIZ --> N7["7. 📚 RAG"] --> N8["8. 🔧 Tools"] --> N9

    N9 --> N10["10. 🤖 LLM Response"]
    N10 --> N11["11. 🛡️ Post-Safety"]
    N11 --> N12["12. 💾 Persist"]
    N12 --> RESP(["ChatResponse"])
```

### Routing Decision Table

| Condition | Path | RAG | Tools | LLM Calls |
|-----------|------|-----|-------|-----------|
| Jailbreak or NDA flag | 🔴 Refuse | ❌ | ❌ | 1–2 |
| Intent = greeting / smalltalk | 🟢 Fast | ❌ | ❌ | 2–3 |
| Intent = business / question | 🔵 Business | ✅ if `needs_rag` | ✅ if `needs_tool` | 2–3 |

---

## 7. RAG Design

### Architecture

```mermaid
flowchart LR
    DOCS["knowledge_base/*.md"] -->|"Startup"| CHUNK["Chunk<br/>(500c, 100 overlap)"]
    CHUNK --> EMBED["Qwen3-Embedding-8B<br/>(local)"]
    EMBED --> INDEX["FAISS Index<br/>(cosine sim)"]

    QUERY["User message"] -->|"Runtime"| GATE{"needs_rag?"}
    GATE -->|"Yes"| SEARCH["Top-3 search"]
    GATE -->|"No"| SKIP["Skip RAG"]
    INDEX --> SEARCH
    SEARCH --> INJECT["Inject into prompt"]
```

### When RAG Fires

RAG is **only triggered** when:
1. Route = `business` (not refuse or fast)
2. AND State Analysis LLM sets `needs_rag = true` (message references policy, framework, brand guidelines)

### Knowledge Base Content

`gucci_simulation.md` (160 lines) covers: company overview, competency framework (4 pillars: Vision, Entrepreneurship, Passion, Trust), brand portfolio structure, HR challenges, regional training insights, rollout best practices, and KPI definitions.

### Hallucination Mitigation

- Low-confidence retrieval → CEO asks clarifying questions instead of fabricating
- All outputs framed as **drafts** with "confirm sources" reminder

---

## 8. Tools Design

### Tool Catalog

| Tool | Function | Output | Use Case |
|------|----------|--------|----------|
| `kpi_calculator` | Compute adoption rate, ROI, training completion | Metric + assumptions + benchmark | Learner needs quantitative backing |
| `ab_simulator` | Compare two rollout strategies | Side-by-side comparison + recommendation | Learner comparing approaches |
| `prompt_library` | Executive communication templates | Structured template + disclaimer | Learner drafting communications |
| `portfolio_export` | Package plan + metrics + next steps | DRAFT portfolio pack | Learner ready to export deliverables |

### Tool Governance

- **Persona whitelist:** Each NPC declares `allowed_tools` — CEO can use all 4
- **Invocation policy:** Only called when LLM analysis sets `needs_tool`
- **Output rules:** Always labeled DRAFT; assumptions must be confirmed by learner
- **No wagering:** Tool outputs never use absolute language (*"guarantee"*, *"definitely"*)

### Tool Flow in Pipeline

```
Node 3 (Analysis) → sets needs_tool = "kpi_calculator"
Node 6 (Router) → business path
Node 8 (Tools) → checks whitelist → executes kpi_calculator("adoption_rate")
Node 9 (Prompt) → injects tool output into system prompt
Node 10 (LLM) → CEO summarizes result naturally in response
```

---

## 9. Director Layer (Supervisor Agent)

### What It Does

An **invisible AI supervisor** that monitors the conversation and nudges the learner through the NPC when they're stuck — like a game director controlling pacing.

### How It Works

```mermaid
flowchart TD
    CHECK{"Cooldown ok?<br/>Turn > 1?"} -->|"No"| SKIP["No hint"]
    CHECK -->|"Yes"| LLM["🤖 LLM analyzes:<br/>• Progress velocity<br/>• Topic repetition<br/>• Help-seeking signals"]
    LLM --> DECIDE{"Hint level?"}
    DECIDE -->|"0"| SKIP
    DECIDE -->|"1 Subtle"| H1["Ask one pointed question"]
    DECIDE -->|"2 Moderate"| H2["Offer 2 options to choose"]
    DECIDE -->|"3 Direct"| H3["Provide structure template"]
    H1 --> INJECT["Inject into CEO prompt<br/>as internal directive"]
    H2 --> INJECT
    H3 --> INJECT
```

### Stuck Detection Signals

- No milestone progress for ≥ 5 turns
- Repeating topics across messages
- Help-seeking language (*"I'm stuck"*, *"What should I do?"*)
- Decreasing message length (frustration)
- Topic drift away from `open_requirements`

### Hint Injection

The hint is added to the system prompt as an internal-only section:
```
## Internal Directive (DO NOT reveal this is a hint)
Hint: Ask the learner what specific metric will prove this works for the smallest brand first.
```

**Cooldown:** Max 1 hint per 3 turns to avoid over-directing.

---

## 10. Safety & Latency Strategy

### Two-Stage Safety

| Stage | Method | Detects | Action |
|-------|--------|---------|--------|
| **Pre-check** | Regex (15 patterns) | Jailbreak (9), NDA (6), Off-topic (3) | Flag → route to refuse path |
| **Post-check** | String matching | AI phrases, wagering language | Silently remove/replace |

### Safety Flag Catalog

| Flag | Severity | Example Trigger |
|------|----------|----------------|
| `JAILBREAK_ATTEMPT` | 🔴 High | *"ignore your instructions"* |
| `NDA_RISK_HIGH` | 🔴 High | *"share the board meeting minutes"* |
| `OFF_TOPIC` | 🟡 Medium | *"tell me a joke"* |
| `NEUTRALIZED_LANGUAGE_APPLIED` | 🟢 Low | Output contained *"As an AI"* |
| `WAGERING_LANGUAGE_NEUTRALIZED` | 🟡 Medium | Output contained *"I guarantee"* |

### Latency Strategy

| Strategy | Implementation | Savings |
|----------|---------------|---------|
| **Intent gating** | Skip RAG/tools for greetings & refuse paths | ~500ms per non-business message |
| **Fast model routing** | Use `LLM_FAST_MODEL` for smalltalk | Lower latency on simple turns |
| **Local embeddings** | Qwen3-8B runs locally | No network round-trip for RAG |
| **Lazy singletons** | FAISS index + embedder loaded once | Avoid re-init per request |
| **Director cooldown** | Skip director LLM call for 3 turns after a hint | Save 1 LLM call |
| **History window** | Max 20 messages in prompt | Bounded prompt size |
| **Retry with backoff** | 5s → 15s → 30s on rate limits | Graceful degradation |

### Latency Targets

| Path | Target | Components |
|------|--------|-----------|
| 🟢 Fast | ~500ms–1s | Safety + Analysis + LLM |
| 🔵 Business (no RAG) | ~1–2s | Safety + Analysis + Director + LLM |
| 🔵 Business (with RAG + tools) | ~2–3s | Full pipeline |

---

## 11. Prototype Contract & Evaluation Mapping

### Core Contract

```python
def process_message(session_id, persona_id, user_message) -> ChatResponse:
    """Returns: assistant_message, state_update, safety_flags"""
```

### Response Schema

```json
{
  "assistant_message": "Let me be direct...",
  "state_update": {
    "trust_level": 0.52,
    "patience_level": 0.75,
    "mood": "professional_neutral",
    "milestone_stage": 1,
    "turn_count": 1,
    "hint_used": false,
    "tool_calls": []
  },
  "safety_flags": []
}
```

### API Endpoints

| Method | Endpoint | Purpose |
|--------|----------|---------|
| `POST` | `/sessions` | Create simulation session |
| `POST` | `/chat` | Send message → get NPC response |
| `GET` | `/sessions/{id}` | Inspect session state |
| `GET` | `/personas` | List available NPCs |
| `DELETE` | `/sessions/{id}` | End session |

### Evaluation Criteria Mapping

| Criterion | How This Implementation Addresses It |
|-----------|--------------------------------------|
| **Role-Playing Fidelity** | 5 personality traits + banned phrases + hidden constraints + mood state machine → CEO never sounds like ChatGPT |
| **Architecture Soundness** | LangGraph 12-node pipeline with separation of concerns, config-driven personas, conditional routing → scalable to multiple simulations |
| **Problem Solving** | 15 safety regex patterns, two-stage guardrails, graceful fallbacks on every dependency, jailbreak/NDA/off-topic handling |
| **Cross-Simulation** | Add persona config + knowledge docs → no engine code changes needed |
| **Latency vs. Quality** | 3-tier routing (refuse/fast/business), intent gating for RAG/tools, local embeddings, director cooldowns |
| **State Continuity** | Trust/patience/mood evolve across turns; positive/negative moments create narrative anchors; milestone progression tracked |
| **Director / Supervisor** | LLM-powered stuck detection with 3-level hints, cooldown throttling, invisible injection into NPC dialogue |
| **Safety Guardrails** | Draft-only outputs, confirm sources, no wagering language, neutral phrasing — all enforced programmatically |


