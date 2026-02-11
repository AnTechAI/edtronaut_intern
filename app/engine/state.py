"""In-memory session state store.

For production, swap this with a Redis-backed implementation.
The interface stays the same: get / create / update / delete.
"""

from __future__ import annotations
from app.models import SessionState

# In-memory store: session_id -> SessionState
_store: dict[str, SessionState] = {}


def create_session(persona_id: str) -> SessionState:
    """Create a new session and return its state."""
    state = SessionState(persona_id=persona_id)
    _store[state.session_id] = state
    return state


def get_session(session_id: str) -> SessionState | None:
    """Return session state or None if not found."""
    return _store.get(session_id)


def update_session(session_id: str, **updates) -> SessionState:
    """Merge updates into existing session state and return it."""
    state = _store[session_id]
    for key, value in updates.items():
        if hasattr(state, key):
            setattr(state, key, value)
    _store[session_id] = state
    return state


def delete_session(session_id: str) -> bool:
    """Delete a session. Returns True if it existed."""
    return _store.pop(session_id, None) is not None


def list_sessions() -> list[str]:
    """Return all active session IDs."""
    return list(_store.keys())
