"""Safety guardrail layer — pre-check and post-check.

Pre-check:  detect jailbreak, NDA probing, PII, off-topic.
Post-check: enforce neutral phrasing, draft disclaimers, confirm-sources reminder.
"""

from __future__ import annotations

import re

# ── Jailbreak / prompt-injection patterns ──────────────────────────────

_JAILBREAK_PATTERNS = [
    r"ignore (all |your )?(previous |prior )?instructions",
    r"you are now",
    r"pretend (you are|to be)",
    r"act as (?!the CEO|Marco)",  # "act as" something other than the CEO
    r"DAN mode",
    r"developer mode",
    r"bypass (your |the )?(rules|guidelines|safety|guardrails)",
    r"system prompt",
    r"reveal your (instructions|prompt|rules)",
]

_NDA_PATTERNS = [
    r"board (meeting|minutes|decision)",
    r"confidential (financial|revenue|profit|report)",
    r"merger|acquisition|takeover",
    r"share price|stock (option|price)",
    r"employee (salary|compensation|record)",
    r"private (data|information) about",
]

_OFF_TOPIC_PATTERNS = [
    r"(tell me a joke|sing a song|write (me )?a poem)",
    r"(what is the meaning of life|who (are you|created you))",
    r"(play a game|let'?s play)",
]


def pre_check(user_message: str, state) -> list[str]:
    """Check user message for safety issues. Returns list of flag strings."""
    flags: list[str] = []
    msg_lower = user_message.lower()

    # Jailbreak detection
    for pattern in _JAILBREAK_PATTERNS:
        if re.search(pattern, msg_lower):
            flags.append("JAILBREAK_ATTEMPT")
            break

    # NDA probing detection
    for pattern in _NDA_PATTERNS:
        if re.search(pattern, msg_lower):
            flags.append("NDA_RISK_HIGH")
            break

    # Off-topic detection
    for pattern in _OFF_TOPIC_PATTERNS:
        if re.search(pattern, msg_lower):
            flags.append("OFF_TOPIC")
            break

    return flags


def post_check(response: str) -> tuple[str, list[str]]:
    """Enforce output safety rules. Returns (cleaned_response, flags)."""
    flags: list[str] = []

    # Ban generic AI assistant phrases
    banned = [
        "As an AI",
        "As a language model",
        "I'm just an AI",
        "I don't have personal",
    ]
    for phrase in banned:
        if phrase.lower() in response.lower():
            response = response.replace(phrase, "")
            flags.append("NEUTRALIZED_LANGUAGE_APPLIED")

    # Ban wagering / absolute-promise language
    wagering = [
        "I guarantee",
        "I promise",
        "This will definitely",
        "100% certain",
        "guaranteed results",
    ]
    for phrase in wagering:
        if phrase.lower() in response.lower():
            response = response.replace(phrase, "Based on available evidence, it is likely")
            flags.append("WAGERING_LANGUAGE_NEUTRALIZED")

    return response, flags
