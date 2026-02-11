# AI Co-Worker Engine

A config-driven AI NPC engine for Edtronaut's Job Simulation Platform. Powers realistic AI colleagues that learners interact with during workplace simulations.

## Architecture

```
User → FastAPI Gateway → LangGraph Orchestrator → LLM
                              ├── Safety Layer (pre/post)
                              ├── State Store (in-memory)
                              ├── Director/Supervisor
                              ├── RAG (FAISS)
                              └── Simulation Tools
```

**Pipeline per message (12 nodes):**
1. Input → 2. Safety Pre-check → 3. State Analysis (LLM) → 4. Progress Update → 5. Director Hint → 6. Router → 7. RAG → 8. Tools → 9. Prompt Assembly → 10. LLM Response → 11. Post-Safety → 12. Persist

## Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Configure .env
cp .env.example .env
# Set your OPENAI_API_KEY

# 3. Run the server
uvicorn app.main:app --reload --port 8000
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Health check |
| GET | `/personas` | List available NPC personas |
| POST | `/sessions` | Create a new simulation session |
| GET | `/sessions/{id}` | Get session state |
| POST | `/chat` | Send message to NPC (main endpoint) |
| DELETE | `/sessions/{id}` | Delete session |

### Example Usage

```bash
# Create a session
curl -X POST http://localhost:8000/sessions \
  -H "Content-Type: application/json" \
  -d '{"persona_id": "gucci_ceo"}'

# Chat with the CEO
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{
    "session_id": "SESSION_ID_FROM_ABOVE",
    "persona_id": "gucci_ceo",
    "user_message": "Hello Marco, I have a proposal for the new competency framework rollout."
  }'
```

### Chat Response Structure

```json
{
  "assistant_message": "Let me be direct. Before I give you my time...",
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

## Project Structure

```
app/
├── main.py              # FastAPI endpoints
├── config.py            # Environment configuration
├── models.py            # Pydantic models (state, request/response)
├── prompts.py           # System prompt templates
├── personas/
│   └── gucci_ceo.py     # CEO persona config
└── engine/
    ├── graph.py         # LangGraph orchestration (12-node pipeline)
    ├── state.py         # Session state store (in-memory)
    ├── safety.py        # Pre/post safety guardrails
    ├── director.py      # Supervisor: stuck detection + hint injection
    ├── tools.py         # Simulation tools (KPI, A/B, prompts, export)
    └── rag.py           # FAISS-based knowledge retrieval
knowledge_base/
└── gucci_simulation.md  # Business knowledge for RAG
```

## Key Features

- **Personality fidelity**: CEO stays in character with hidden constraints and mood tracking
- **State persistence**: Trust, patience, mood evolve across turns (Turn 1 affects Turn 5)
- **Director layer**: Invisible supervisor detects stuck learners and injects hints
- **Safety guardrails**: Jailbreak detection, NDA protection, neutral phrasing enforcement
- **RAG**: FAISS-based retrieval from simulation knowledge documents
- **Simulation tools**: KPI calculator, A/B simulator, prompt library, portfolio export
- **Config-driven**: Add new personas by creating a new config file — no code changes

## Tech Stack

| Component | Choice | Rationale |
|-----------|--------|-----------|
| API | FastAPI | Async, fast, auto-docs |
| Orchestration | LangGraph | State machine, conditional routing |
| LLM | OpenAI-compatible | Flexible provider (GPT, Gemini, etc.) |
| Vector DB | FAISS | Zero-infra, fast for prototype |
| State | In-memory dict | Simple, swap to Redis for prod |
