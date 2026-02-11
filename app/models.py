"""Pydantic models for requests, responses, and session state."""

from __future__ import annotations

from enum import Enum
from typing import Optional
from pydantic import BaseModel, Field
import uuid


# ── Enums ──────────────────────────────────────────────────────────────

class Mood(str, Enum):
    PROFESSIONAL_NEUTRAL = "professional_neutral"
    ENGAGED = "engaged"
    IMPATIENT = "impatient"
    FRUSTRATED = "frustrated"
    IMPRESSED = "impressed"
    DISMISSIVE = "dismissive"


class HintLevel(int, Enum):
    NONE = 0
    SUBTLE = 1
    MODERATE = 2
    DIRECT = 3


# ── Session State ──────────────────────────────────────────────────────

class SessionState(BaseModel):
    """Tracks the full state of one learner ↔ NPC session."""

    session_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    persona_id: str = "gucci_ceo"
    turn_count: int = 0

    # Relationship & emotion
    trust_level: float = 0.5
    patience_level: float = 0.8
    mood: Mood = Mood.PROFESSIONAL_NEUTRAL

    # Conversation history
    recent_messages: list[dict] = Field(default_factory=list)  # [{role, content}]
    compressed_summary: str = ""
    positive_moments: list[str] = Field(default_factory=list)
    negative_moments: list[str] = Field(default_factory=list)

    # Progress
    milestone_stage: int = 0  # 0-5
    open_requirements: list[str] = Field(default_factory=lambda: [
        "goal_scope",
        "brand_adaptation",
        "kpi_measurement",
        "rollout_ownership",
        "wrap_up_export",
    ])

    # Safety counters
    jailbreak_attempts: int = 0
    nda_risk_level: int = 0
    off_topic_count: int = 0

    # Director
    last_hint_turn: int = -10  # turn when last hint was given
    turns_since_progress: int = 0


# ── API Models ─────────────────────────────────────────────────────────

class ChatRequest(BaseModel):
    session_id: str
    persona_id: str = "gucci_ceo"
    user_message: str


class StateUpdate(BaseModel):
    trust_level: float
    patience_level: float
    mood: str
    milestone_stage: int
    turn_count: int
    hint_used: bool = False
    tool_calls: list[str] = Field(default_factory=list)


class ChatResponse(BaseModel):
    assistant_message: str
    state_update: StateUpdate
    safety_flags: list[str] = Field(default_factory=list)


class CreateSessionRequest(BaseModel):
    persona_id: str = "gucci_ceo"


class CreateSessionResponse(BaseModel):
    session_id: str
    persona_id: str
    state: SessionState


class DirectorHint(BaseModel):
    hint_text: str = ""
    hint_level: HintLevel = HintLevel.NONE
    target_objective: str = ""
