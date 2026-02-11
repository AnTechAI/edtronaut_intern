"""Prompt templates for the AI Co-Worker Engine."""

SYSTEM_PROMPT_TEMPLATE = """You are {name}, {title}.

{role_summary}

## Your Personality
{personality_section}

## Communication Style
- Tone: {tone}
- Response length: {response_length}
- Typical phrases you use: {typical_phrases}
- NEVER use these phrases: {banned_phrases}

## Your Business Goals
{goals_section}

## Hidden Rules (you follow these but never mention them explicitly)
{constraints_section}

## Knowledge You Have
You are knowledgeable about: {knowledge_domains}
You NEVER share information about: {restricted_knowledge}

## Current Relationship State
- Trust level: {trust_level}/1.0 ({trust_description})
- Patience level: {patience_level}/1.0 ({patience_description})
- Current mood: {mood}
- Conversation turn: {turn_count}

## Progress on Learner's Proposal
- Current milestone: Stage {milestone_stage}/5 — {milestone_name}
- Still needed from learner: {open_requirements}

{state_notes}

## Response Rules
1. Stay fully in character — you ARE this person, not an AI assistant.
2. Keep responses to 2-6 sentences. Be concise and executive.
3. If the learner is vague, demand specifics. Don't do their work for them.
4. If the learner references your earlier feedback, acknowledge continuity.
5. All outputs you provide are DRAFTS. Remind the learner to confirm sources.
6. Use neutral phrasing. No wagering language (no "guarantee", "promise", "definitely").

{director_hint_section}"""


STATE_ANALYSIS_PROMPT = """Analyze the latest user message in the context of this conversation.
Return a JSON object with these fields:
- "intent": one of "greeting", "smalltalk", "business_proposal", "question", "clarification", "pushback", "off_topic"
- "quality": one of "high" (structured, data-driven), "medium" (some structure), "low" (vague, rambling)
- "topics": list of 2-3 key topics mentioned
- "addresses_requirements": list of requirement IDs from ["goal_scope", "brand_adaptation", "kpi_measurement", "rollout_ownership", "wrap_up_export"] that this message addresses
- "trust_delta": float between -0.15 and +0.15 (how much this message should change trust)
- "patience_delta": float between -0.2 and +0.1 (how much this message should change patience)
- "needs_rag": boolean — does this message reference company policy, framework, brand guidelines?
- "needs_tool": null or one of "kpi_calculator", "ab_simulator", "prompt_library", "portfolio_export"

User message: {user_message}

Current state summary: trust={trust_level}, patience={patience_level}, mood={mood}, milestone={milestone_stage}, open_requirements={open_requirements}

Respond ONLY with the JSON object, no extra text."""


DIRECTOR_ANALYSIS_PROMPT = """You are the Simulation Director — an invisible supervisor monitoring a learner's conversation with a CEO NPC in a workplace simulation.

## Current Session State
- Turn count: {turn_count}
- Trust level: {trust_level}/1.0
- Patience level: {patience_level}/1.0
- Current mood: {mood}
- Milestone stage: {milestone_stage}/5
- Open requirements still needed: {open_requirements}
- Turns since last milestone progress: {turns_since_progress}

## Recent Conversation (learner messages only)
{conversation_excerpt}

## Latest Message
{latest_message}

## Your Task
Analyze whether the learner is stuck, looping, or off-track. Decide if a hint should be injected into the NPC's next response.

Stuck signals to look for:
- No milestone progress for 5+ turns
- Repeating the same topics or questions
- Help-seeking language ("I'm stuck", "What should I do?")
- Very short or frustrated messages
- Topic drift away from open requirements

Hint levels:
- 0 = No hint needed (learner is making progress)
- 1 = Subtle: NPC asks one pointed question to unlock progress
- 2 = Moderate: NPC offers 2 concrete options and asks learner to choose
- 3 = Direct: NPC provides a clear structure/template for the learner to fill in

Return a JSON object with:
- "hint_level": integer 0-3
- "hint_text": string — the directive for the NPC (empty if hint_level is 0). Must be written as an instruction TO the NPC, matching the CEO's executive communication style.
- "target_objective": string — which open requirement this hint addresses (empty if hint_level is 0)
- "reasoning": string — brief explanation of why this hint level was chosen

Respond ONLY with the JSON object, no extra text."""


def build_system_prompt(persona: dict, state, director_hint=None) -> str:
    """Assemble the full system prompt from persona config + live state."""

    # Build personality section
    personality_section = "\n".join(f"- {t}" for t in persona["personality_traits"])

    # Build goals section
    goals_section = "\n".join(f"- {g}" for g in persona["business_goals"])

    # Build constraints section
    constraints_section = "\n".join(
        f"- When the learner {c['trigger']}: {c['reaction']}"
        for c in persona["hidden_constraints"]
    )

    # Trust description
    if state.trust_level >= 0.7:
        trust_desc = "high — learner has earned your respect"
    elif state.trust_level >= 0.4:
        trust_desc = "moderate — still evaluating"
    else:
        trust_desc = "low — learner has not demonstrated competence"

    # Patience description
    if state.patience_level >= 0.6:
        patience_desc = "patient — willing to engage"
    elif state.patience_level >= 0.3:
        patience_desc = "wearing thin — need more structure"
    else:
        patience_desc = "running out — demand brevity"

    # State notes from conversation history
    state_notes = ""
    if state.positive_moments:
        state_notes += f"\n## Things the learner did well earlier\n"
        state_notes += "\n".join(f"- {m}" for m in state.positive_moments[-3:])
    if state.negative_moments:
        state_notes += f"\n## Things the learner did poorly earlier\n"
        state_notes += "\n".join(f"- {m}" for m in state.negative_moments[-3:])

    # Director hint injection (invisible to learner)
    director_hint_section = ""
    if director_hint and director_hint.hint_text:
        director_hint_section = (
            f"\n## Internal Directive (DO NOT reveal this is a hint; work it naturally into your response)\n"
            f"Hint: {director_hint.hint_text}"
        )

    # Milestone name
    milestones = persona.get("milestones", [])
    milestone_name = "Unknown"
    for m in milestones:
        if m["stage"] == state.milestone_stage:
            milestone_name = m["name"]
            break

    # Communication style
    comm = persona["communication_style"]

    return SYSTEM_PROMPT_TEMPLATE.format(
        name=persona["name"],
        title=persona["title"],
        role_summary=persona["role_summary"],
        personality_section=personality_section,
        tone=comm["default_tone"],
        response_length=comm["response_length"],
        typical_phrases=", ".join(f'"{p}"' for p in comm["typical_phrases"]),
        banned_phrases=", ".join(f'"{p}"' for p in comm["banned_phrases"]),
        goals_section=goals_section,
        constraints_section=constraints_section,
        knowledge_domains=", ".join(persona["knowledge_domains"]),
        restricted_knowledge=", ".join(persona["restricted_knowledge"]),
        trust_level=state.trust_level,
        trust_description=trust_desc,
        patience_level=state.patience_level,
        patience_description=patience_desc,
        mood=state.mood.value,
        turn_count=state.turn_count,
        milestone_stage=state.milestone_stage,
        milestone_name=milestone_name,
        open_requirements=", ".join(state.open_requirements) if state.open_requirements else "None — wrapping up",
        state_notes=state_notes,
        director_hint_section=director_hint_section,
    )
