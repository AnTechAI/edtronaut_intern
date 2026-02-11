# Data Flow — Sequence Diagram

> End-to-end message lifecycle: from user input to NPC response

```mermaid
sequenceDiagram
    actor Learner
    participant UI as Chat UI
    participant API as FastAPI Gateway
    participant Graph as LangGraph Pipeline
    participant Safety as Safety Layer
    participant LLM_A as LLM (Analysis)
    participant Director as Director Agent
    participant RAG as FAISS RAG
    participant Tools as Sim Tools
    participant LLM_R as LLM (Response)
    participant State as State Store

    Learner->>UI: Send message
    UI->>API: POST /chat {session_id, persona_id, user_message}

    API->>State: get_session(session_id)
    State-->>API: SessionState

    API->>Graph: process_message(session_id, persona_id, message)

    Note over Graph: Node 1: Input
    Graph->>State: Append message, increment turn

    Note over Graph: Node 2: Safety Pre-Check
    Graph->>Safety: pre_check(message, state)
    Safety-->>Graph: [flags] or []

    alt Jailbreak/NDA detected
        Note over Graph: Route → refuse_redirect
    end

    Note over Graph: Node 3: State Analysis
    Graph->>LLM_A: Analyze intent, quality, topics, deltas
    LLM_A-->>Graph: {intent, quality, trust_delta, needs_rag, needs_tool}

    Note over Graph: Node 4: Progress Update
    Graph->>Graph: Apply trust/patience deltas, compute mood, advance milestone

    Note over Graph: Node 5: Director Check
    Graph->>Director: analyze(state, message)
    Director->>LLM_A: Stuck/loop analysis prompt
    LLM_A-->>Director: {hint_level, hint_text, target_objective}
    Director-->>Graph: DirectorHint

    Note over Graph: Node 6: Router
    Graph->>Graph: Determine path (refuse_redirect / fast / business)

    opt needs_rag = true
        Note over Graph: Node 7: RAG
        Graph->>RAG: retrieve(query, top_k=3)
        RAG-->>Graph: [{content, source, score}]
    end

    opt needs_tool ≠ null
        Note over Graph: Node 8: Tools
        Graph->>Tools: Execute tool (KPI/AB/Prompt/Export)
        Tools-->>Graph: {tool results}
    end

    Note over Graph: Node 9: Prompt Assembly
    Graph->>Graph: Build system prompt + persona + state + RAG + tools + hint

    Note over Graph: Node 10: LLM Response
    Graph->>LLM_R: Generate NPC response (persona in-character)
    LLM_R-->>Graph: assistant_message

    Note over Graph: Node 11: Post-Safety
    Graph->>Safety: post_check(response)
    Safety-->>Graph: (cleaned_response, extra_flags)

    Note over Graph: Node 12: Persist
    Graph->>State: update_session(state)

    Graph-->>API: ChatResponse {message, state_update, safety_flags}
    API-->>UI: JSON Response
    UI-->>Learner: Display NPC message + state indicators
```
