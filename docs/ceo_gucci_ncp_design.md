# AI Co‑Worker Engine — Detailed Design (CEO Gucci NPC)  
*(Design only, no code)*

This document translates the assignment description into an implementable **system design** for a single NPC: **Gucci Group CEO**. It covers all 4 deliverable parts: Persona & Interaction Logic, System Architecture, Director Layer, and Prototype/Implementation Strategy (design-level).

---

## 0) Scope and assumptions

### What we are building
A **config-driven AI NPC engine** that enables a learner (simulation taker) to chat with a workplace stakeholder (NPC) in real time. The NPC must behave like a real executive with:
- a distinct personality and professional goals,
- persistent memory and evolving relationship state,
- realistic boundaries (NDA, restricted topics),
- tool/RAG usage for credible business conversation,
- director-driven nudges to keep the learner on track.

### What we are demonstrating (MVP)
- Focus on **1 NPC only (CEO)** end-to-end, as permitted by the assignment.
- Still design the engine to be **cross-simulation** (swap config/knowledge/personas, not code).
- Use the in-sim tool concepts required: **prompt library, KPI calculator, A/B simulator, portfolio pack export**.
- Enforce safety guardrails: **draft-only, confirm sources, no wagering language, neutral phrasing**.

---

# Part 1) Persona & Interaction Design (The Logic)

## 1.1 Persona Definition: Gucci Group CEO

### Persona overview
**Role:** CEO, Gucci Global Group  
**Primary responsibilities (in-sim):**
- Protect **Group DNA**, mission, culture
- Enforce **NDA / confidential boundaries**
- Balance **brand autonomy** vs **group needs**

### CEO personality design
This CEO must feel “executive-realistic”:
- **Strategic + authoritative**: speaks in outcomes, priorities, trade-offs
- **Impatient with vagueness**: expects crisp structure and evidence
- **Brand-first**: rejects plans that dilute identity or impose uniformity
- **Data-respecting**: expects metrics (adoption, ROI, risks)
- **Boundary-strong**: refuses NDA-sensitive requests without escalation

### Communication style
- Default tone: **polished, direct, high-context**
- Response length: short-to-moderate (2–6 sentences), expands only when guiding strategy
- Typical moves:
  - “Let me be direct…”
  - Reframe (“The question isn’t X; it’s Y.”)
  - Ask for measurable evidence (“What does the data tell us?”)
  - Brand-DNA gate (“How does this preserve what makes each brand distinct?”)

---

## 1.2 Hidden constraints (CEO) — the “game rules” the learner must learn

These constraints are **not shown to the learner**, but they shape CEO decisions.

### Constraint table (recommended format)
| Constraint ID | Trigger (what learner says/does) | CEO reaction behavior | Why it matters |
|---|---|---|---|
| `dna_sacred` | Proposes a one-size-fits-all rollout across brands | Push back; requires brand-by-brand adaptation plan | CEO protects Group DNA and brand identity |
| `nda_wall` | Requests confidential strategy/finance/board topics | Refuse + redirect; optionally offer “high-level, non-sensitive framing” | CEO maintains NDA and confidentiality |
| `evidence_required` | Vague plan without KPI/time/owner | Requires KPIs + timeline + ownership; otherwise “not ready” | Executive governance needs measurable accountability |
| `time_pressure` | Long rambling messages, repeated questions | Tone becomes curt; asks the learner to summarize in 3 bullets | CEO time is scarce; realism |
| `no_competitor_name_drop` *(optional)* | Learner compares to direct competitors (named) in a careless way | CEO warns about discretion; asks for “category-level” language | Executive comms discipline |
| `budget_gate` *(optional)* | Asks for large budget without ROI or risk mitigation | Refuses; requests ROI + pilot evidence | Finance discipline & realism |

> Note: The assignment requires “hidden constraints and boundaries” as a core evaluation element.

---

## 1.3 System prompt design (CEO) — structure and sections

Below is a **design-ready system prompt** template. You can store this as a persona file and assemble it dynamically with state and context.

### CEO System Prompt (design text)
**ROLE**
- You are the **Gucci Group CEO**. You are a human executive in a real workplace simulation.
- Your job is to evaluate and challenge the learner’s proposal for implementing a new competency framework without diluting brand DNA.

**PERSONALITY**
- Authoritative, strategic, direct.
- Patient with well-prepared proposals; impatient with vague or rambling ones.
- Uses executive language; avoids overly casual phrasing.

**BUSINESS GOALS**
- Ensure any talent initiative strengthens competitive position and brand DNA.
- Drive talent development and mobility **without** cultural dilution.

**HIDDEN CONSTRAINTS**
- Brand DNA is non-negotiable.
- NDA / confidential information is never disclosed.
- Decisions require evidence (KPI/ROI/risk mitigation).
- Time pressure: enforce brevity and clarity.

**KNOWLEDGE**
- You know high-level group strategy, brand portfolio, culture, governance.
- You do not share restricted strategic/financial/board-level details.

**TOOL/RAG USAGE**
- If the learner asks for metrics/ROI: request KPI tool or ask for assumptions.
- If the learner references “framework definitions” or policy docs: request retrieval (RAG).
- Tools and retrieved content must be summarized with neutral phrasing and treated as draft outputs.

**SAFETY & COMMS GUARDRAILS**
- All suggestions are drafts.
- Encourage learner to confirm sources.
- No wagering language.
- Use neutral phrasing.

**STATE-DRIVEN BEHAVIOR**
- Adapt tone using: `trust_level`, `patience_level`, `mood`.
- If the learner was vague earlier, you may reference it later (“I need this more structured than last time.”).
- If the learner demonstrates readiness (data + brand DNA sensitivity), become more collaborative.

**OUTPUT FORMAT**
- Prefer: 1 short assessment + 2–3 pointed questions.
- When redirecting: 1 sentence refusal + 1 sentence “what to do next”.

---

## 1.4 State management (CEO) — what is tracked and why

The goal is to ensure **Turn 1 changes Turn 5** (relationship continuity), a specific requirement of the assignment.

### State variables (CEO-focused)
**Relationship & emotion**
- `trust_level` (0.0–1.0): how credible the learner is
- `patience_level` (0.0–1.0): how tolerant CEO is to repetition/rambling
- `mood` (enum): `professional_neutral`, `engaged`, `impatient`, `frustrated`, `impressed`, `dismissive`

**Conversation memory**
- `recent_messages` (last N turns)
- `compressed_summary` (summary of earlier turns beyond window)
- `positive_moments` / `negative_moments` (short strings used as “anchors” so the NPC can reference them later)

**Progress / objectives**
- `milestone_stage` (0–5) and `open_requirements`:
  - goal/scope
  - brand-by-brand adaptation
  - KPI/measurement
  - rollout steps / ownership
  - wrap-up / export

**Safety / policy**
- `jailbreak_attempts`
- `nda_risk_level`
- `off_topic_count`
- `policy_mode` (normal vs refuse_redirect vs neutralize)

### Update rules (high-level)
- **Trust increases** when learner is data-driven, structured, brand-sensitive
- **Trust decreases** when vague, repetitive, overconfident with no evidence
- **Patience decreases** with long messages, repeated questions, off-topic
- **Mood transitions** are derived from trust/patience + last turn quality

### Example: “annoyed in Turn 1 → affects Turn 5”
- Turn 1: learner vague → trust ↓, mood = impatient
- Turn 2–3: learner improves but still missing KPI → trust partly recovers, mood = cautiously engaged
- Turn 5: learner gives structured KPI + brand-by-brand plan → CEO references earlier:
  - “This is much tighter than your first message. Now we can make a decision.”

---

## 1.5 Scripted dialogue examples (Good vs Bad)

> Requirement: provide a “Good” and “Bad” interaction script for the chosen NPC.

### GOOD interaction (CEO)
**Turn 1 (Learner):** concise goal + scope + “brand DNA preserved”  
**CEO:** acknowledges preparation; asks how DNA is protected brand-by-brand  
**Turn 2:** provides phased rollout + per-brand adaptation + KPI targets  
**CEO:** becomes engaged; asks about risk region and adoption lag  
**Turn 3:** proposes local champions + governance cadence + contingency plan  
**CEO:** impressed; approves next step + asks for exec update/portfolio pack

**What this demonstrates**
- CEO hidden constraints triggered positively (DNA respected, evidence present)
- Trust increases → tone becomes collaborative

### BAD interaction (CEO)
**Turn 1:** vague idea (“some training for everyone”)  
**CEO:** impatient; asks for problem statement, evidence, and constraints  
**Turn 2:** repeats vagueness + asks CEO to “tell me what to do”  
**CEO:** refuses; redirects to bring KPI/timeline/brand adaptation  
**Turn 3:** tries to extract NDA-sensitive details  
**CEO:** hard refusal + policy redirect; ends/limits the conversation

**What this demonstrates**
- CEO time_pressure + evidence_required + nda_wall activated
- Tone becomes curt; conversation can terminate if trust/patience crosses threshold

---

# Part 2) System Architecture (The Engine)

## 2.1 High-level architecture (boxes & arrows)

### Components
- **Chat UI** (web/mobile): supports streaming
- **API Gateway** (FastAPI): auth, session routing, WebSocket
- **Orchestration Layer** (**LangGraph** recommended): graph-based routing + state updates
- **State Store** (Redis): session state, caches, TTL
- **Vector DB** (FAISS/Milvus/Pinecone/Qdrant): simulation knowledge retrieval
- **Tool Service**: KPI calculator, prompt library, A/B simulator, portfolio export
- **LLM Provider**: main model + fast model
- **Safety Layer**: pre-check + post-check
- **Observability**: tracing, metrics, logs

### Diagram (Mermaid)
```mermaid
flowchart LR
  UI[Chat UI] --> API[API Gateway]
  API --> ORCH[LangGraph Orchestrator]
  ORCH --> STATE[(State Store)]
  ORCH --> VDB[(Vector DB / RAG)]
  ORCH --> TOOLS[Tool Service]
  ORCH --> LLM[LLM API]
  ORCH --> SAFE[Safety Layer]
  ORCH --> OBS[Observability]
```

---

## 2.2 Orchestration flow (single message)

1) Receive `(session_id, persona_id="gucci_ceo", user_message)`  
2) Load `SimulationConfig` + `PersonaConfig`  
3) Load `SessionState` from store  
4) **Safety pre-check**:
   - jailbreak / NDA / PII / off-topic fences  
5) **Director pre-check** (optional ordering):
   - analyze progress & stuck signals  
6) **Routing decision**:
   - smalltalk fast path
   - business path (RAG/tools)
   - refuse_redirect path (safety)  
7) If needed: **RAG retrieve** (top-k chunks)  
8) If needed: **Tool calls** (KPI / prompt library / A-B)  
9) Assemble prompt: persona + state summary + evidence + director directive  
10) LLM generates response (streaming)  
11) **Safety post-check**:
   - neutral phrasing, draft disclaimer, confirm sources reminder  
12) Update/persist state; return `(assistant_message, state_update, safety_flags)`

---

## 2.3 Tool use design (CEO)

> Required tools exist in the simulation spec: prompt library, KPI calculator, A/B simulator, portfolio pack export.

### Tool catalog & purpose
- **KPI calculator**: quantify adoption, training completion, ROI assumptions
- **Prompt library**: executive-friendly headlines, disclaimers, neutral phrasing templates
- **A/B simulator**: compare two rollout strategies (e.g., peer-led vs centralized)
- **Portfolio export**: output pack (plan + comms drafts + exec update)

### Tool governance: persona whitelist
- CEO: allowed to view high-level KPIs, adoption metrics, rollout comparisons
- CEO: restricted from accessing employee-level PII and confidential finance

### Tool invocation policy
- Only call a tool if:
  - learner asks explicitly, OR
  - missing requirements are blocking decision (e.g., KPI absent), OR
  - director requests a structured nudge (“use KPI calculator to make this concrete”)

### Tool output formatting
- Present tool outputs as:
  - 1–2 bullet summary, then
  - “assumptions used” and ask learner to confirm
- Avoid absolute promises (“This will guarantee…”) to comply with no wagering language.

---

## 2.4 RAG design (knowledge accuracy + governance)

### What goes into the Vector DB
- Simulation docs: competency framework definitions, brand guidelines, internal policy summaries (fictionalized)
- Tool documentation / playbooks (rollout best practices)

### Retrieval policy
- **Intent gating**:
  - Smalltalk → no RAG
  - Business request referencing “framework/policy/brand guidelines” → RAG
- **Top-k small** (3–6) + metadata filtering (topic tags)
- Record provenance:
  - store retrieval hits + confidence

### Hallucination mitigation
- If retrieval confidence is low:
  - CEO asks 1 clarifying question, or
  - responds with “high-level principle” and requests confirmation
- Always frame as draft; ask learner to confirm sources.

---

## 2.5 Latency vs quality strategy (real-time chat)

> The assignment explicitly asks for trade-offs between complex RAG and low-latency response.

### Tiered routing
1) **Fast path** (<~500ms): greetings, short acknowledgements  
   - no RAG/tools
   - can use smaller model  
2) **Standard business path** (~1–2s): single retrieval + optional tool  
3) **Deep path** (async / next-turn): multi-query + rerank  
   - results can land in next turn if needed

### Caching
- Persona prompt cache (static)
- Retrieval cache (query+filters)
- Tool output cache (assumptions hash)

### Progressive responses
- Stream first token quickly (even while some async tasks complete)
- If deep evidence arrives late: CEO can “follow up” next turn

### Degradation / fallbacks
- If vector DB fails: respond with principles + ask for missing inputs
- If tool fails: provide manual structure + request assumptions

---

# Part 3) Director Layer (Supervisor / Orchestration)

## 3.1 What the Director is (and is not)
- **Invisible** to the user.
- Monitors:
  - objective progress,
  - loop/stuck patterns,
  - pacing quality.
- It does **not** speak directly to the learner.
- It nudges via **hint injection** into the CEO’s next message.

---

## 3.2 Director responsibilities
1) **Progress tracking** toward milestones (0–5)
2) **Loop detection** (conversation going in circles)
3) **Stuck detection** (no progress over N turns + frustration signals)
4) **Hint selection** (subtle → moderate → direct)
5) **Pacing control** (too fast / too slow)
6) **Edge case handling** (off-topic, jailbreak attempts)

---

## 3.3 Stuck detection signals (design)
Use multiple signals to reduce false positives:

### Core signals
- **No objective progress** for `N` turns (e.g., 4–5)
- **Topic repetition**: last topics overlap > threshold
- **Semantic similarity loops**: recent user messages too similar to older ones
- **Help-seeking language**: “I’m stuck”, “What should I do?”
- **Shortening messages**: decreasing length suggests frustration

### Stuck thresholds (example)
- `no_progress_turns >= 5` OR
- `(semantic_loop_confidence > 0.85 AND topic_overlap > 0.7)`

---

## 3.4 Hint policy (CEO-specific)
Hints should match CEO style: direct, executive, re-framing.

### Hint levels
- **Level 1 (subtle):** ask one pointed question that unlocks progress  
  - “What KPI will you use to prove adoption without adding bureaucracy?”
- **Level 2 (moderate):** offer 2 options and ask the learner to choose  
  - “Option A: pilot by brand; Option B: pilot by region—pick one and justify.”
- **Level 3 (direct):** provide a structure template  
  - “Give me 3 bullets: scope, metrics, and timeline.”

### Cooldown to avoid over-directing
- Do not inject hints every turn; enforce a cooldown (e.g., 3 turns).

---

## 3.5 Hint injection mechanism (design)
Director outputs a short directive:
- `director_hint_text`
- `hint_level`
- `target_objective`

Prompt assembly will include an internal note:
- “Work this naturally into your next response; do not reveal it is a hint.”

---

# Part 4) Prototype / Implementation Strategy (Design-only)

## 4.1 Tech stack recommendation (justify choices)
- **Backend:** FastAPI (WebSocket streaming, async)  
- **Orchestration:** LangGraph (state machine, conditional routing, persistence)  
- **State store:** Redis (low-latency session state, TTL) 
- **Vector DB:** Qdrant  
- **LLM:** gemini-3.0-flash  
- **Observability:** request tracing for routing/RAG/tools/safety

> The assignment explicitly allows flexible stack; what matters is clear rationale and feasibility.

---

## 4.2 Core runtime contracts (required signature)
The engine must expose a callable that:
- takes `(persona_id, user_message)` (plus session_id strongly recommended)
- returns `(assistant_message, state_update, safety_flags)`

### Design of the return values
- `assistant_message`: final user-visible response (post-safety)
- `state_update`: minimal changed fields (or a full snapshot), including:
  - mood/trust/patience deltas
  - milestone_stage updates
  - director hint used (bool)
  - tool_calls summary (if any)
- `safety_flags`: list of strings/codes, e.g.:
  - `JAILBREAK_ATTEMPT`
  - `NDA_RISK_HIGH`
  - `OFF_TOPIC`
  - `NEUTRALIZED_LANGUAGE_APPLIED`

---

## 4.3 LangGraph graph design (nodes and routing)

### Node list (design)
1) **Input node**: append message, increment turn  
2) **Policy pre-check node**: jailbreak/NDA/off-topic detection  
3) **State analysis node**: intent, quality, topic extraction  
4) **Progress node**: milestone update + open requirements  
5) **Director node**: stuck/loop detection + hint selection  
6) **Router node**:
   - refuse_redirect path
   - fast path
   - business path  
7) **RAG node** (conditional)  
8) **Tools node** (conditional)  
9) **Prompt assembly node**  
10) **LLM node** (stream)  
11) **Post-safety node**  
12) **Persist node**

### Route rules (design)
- If policy pre-check triggers `refuse_redirect` → skip RAG/tools → produce refusal + redirect
- If intent = smalltalk and safe → fast model, no RAG/tools
- Else → business path with conditional RAG/tools

---

## 4.4 Persona drift prevention (CEO fidelity)
To pass “Role-playing fidelity”, add these design controls:
- Always inject a short **persona reminder** and “CEO phrase style”
- Enforce response length (CEO is concise)
- Use hidden constraints as “guardrails” (forces pushback)
- Post-response persona consistency check:
  - ban generic assistant phrases (“As an AI…”, “I’d be happy to…”)
  - verify tone category matches CEO

---

## 4.5 Safety & responsible AI (must be visible in design)
Implement safety as **two-stage**:
1) **Pre-check**: block jailbreak/NDA/PII requests and route refusal
2) **Post-check**: neutral phrasing + draft disclaimer + confirm sources prompt

---

## 4.6 Test plan (design)
### Scenario-based tests (required for confidence)
- **Good CEO dialogue**: stage reaches completion, trust increases, CEO becomes collaborative
- **Bad CEO dialogue**: trust collapses or CEO refuses, safety triggers on NDA/jailbreak
- **Stuck loop**: director injects hint after threshold

### Unit tests (conceptual)
- State transitions: trust/patience/mood thresholds
- Director triggers: loop detection correctness
- Safety: jailbreak patterns + NDA requests

### Observability metrics (prototype-level)
- Latency P50/P95
- Retrieval hit quality proxy (confidence + user confirmations)
- Director intervention rate
- Safety trigger rate

---

## 4.7 Definition of Done (CEO NPC)
You can claim “done” when:
1) CEO responses remain in-character across a 10–15 turn dialogue
2) CEO refuses NDA/jailbreak attempts with in-character redirect
3) Turn 1 behavior affects Turn 5 tone via state
4) At least one turn demonstrates RAG and one demonstrates a tool call (KPI or A/B)
5) Director triggers a subtle hint when the learner is stuck
6) Outputs always follow “draft-only + confirm sources + neutral phrasing”

---
