"""Director / Supervisor layer — invisible to the learner.

Uses Gemini LLM to analyze conversation state, detect stuck loops,
and produce hint directives that get injected into the NPC's next response.
This is a Supervisor Agent: it monitors the chat but is never visible to the user.
"""

from __future__ import annotations

import json
import logging

from app.models import SessionState, DirectorHint, HintLevel
from app.config import settings
from app.engine.llm import llm_chat
from app.prompts import DIRECTOR_ANALYSIS_PROMPT

logger = logging.getLogger(__name__)


def analyze(state: SessionState, user_message: str) -> DirectorHint:
    """Analyze session state using LLM and return a hint directive (if needed).

    The supervisor is invisible to the user. It examines conversation history,
    milestone progress, and relationship state, then decides whether the learner
    needs a nudge and generates a persona-appropriate hint.
    """

    # Don't hint too frequently — enforce cooldown
    turns_since_last_hint = state.turn_count - state.last_hint_turn
    if turns_since_last_hint < settings.HINT_COOLDOWN_TURNS:
        return DirectorHint()

    # Don't analyze on the very first turn
    if state.turn_count <= 1:
        return DirectorHint()

    # Build conversation excerpt for the supervisor to review
    recent_user_msgs = [
        m["content"] for m in state.recent_messages if m["role"] == "user"
    ][-5:]
    conversation_excerpt = "\n".join(
        f"  Turn {i+1}: {msg}" for i, msg in enumerate(recent_user_msgs)
    )

    # Build the supervisor prompt
    prompt = DIRECTOR_ANALYSIS_PROMPT.format(
        conversation_excerpt=conversation_excerpt,
        latest_message=user_message,
        trust_level=state.trust_level,
        patience_level=state.patience_level,
        mood=state.mood.value,
        milestone_stage=state.milestone_stage,
        open_requirements=", ".join(state.open_requirements) if state.open_requirements else "None",
        turns_since_progress=state.turns_since_progress,
        turn_count=state.turn_count,
    )

    try:
        result = llm_chat(
            [
                {
                    "role": "system",
                    "content": (
                        "You are an invisible Simulation Director / Supervisor Agent. "
                        "You monitor workplace simulation conversations and decide "
                        "when a learner needs guidance. You NEVER speak to the learner "
                        "directly — you inject hints through the NPC's dialogue. "
                        "Return only valid JSON."
                    ),
                },
                {"role": "user", "content": prompt},
            ],
            model=settings.LLM_FAST_MODEL,
        )

        # Parse JSON from response (handle markdown code blocks)
        result = result.strip()
        if result.startswith("```"):
            result = result.split("\n", 1)[1].rsplit("```", 1)[0]
        parsed = json.loads(result)

        hint_level_raw = parsed.get("hint_level", 0)
        hint_level = HintLevel(max(0, min(3, int(hint_level_raw))))

        if hint_level == HintLevel.NONE:
            return DirectorHint()

        return DirectorHint(
            hint_level=hint_level,
            hint_text=parsed.get("hint_text", ""),
            target_objective=parsed.get("target_objective", ""),
        )

    except (json.JSONDecodeError, Exception) as e:
        logger.warning(f"Director LLM analysis failed: {e}. No hint this turn.")
        return DirectorHint()
