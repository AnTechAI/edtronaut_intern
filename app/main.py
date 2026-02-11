"""AI Co-Worker Engine — FastAPI Application.

REST API for interacting with AI NPC co-workers in workplace simulations.
"""

from __future__ import annotations

import os
import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse

from app.models import (
    ChatRequest, ChatResponse,
    CreateSessionRequest, CreateSessionResponse,
    SessionState,
)
from app.engine import state as state_store
from app.engine.graph import process_message, PERSONAS

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Startup and shutdown events."""
    logger.info("🚀 AI Co-Worker Engine starting up...")
    logger.info(f"   Available personas: {list(PERSONAS.keys())}")
    yield
    logger.info("👋 AI Co-Worker Engine shutting down.")


app = FastAPI(
    title="AI Co-Worker Engine",
    description="Config-driven AI NPC engine for workplace simulations",
    version="0.1.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


# ── Endpoints ──────────────────────────────────────────────────────────


# Mount static files (chat UI)
_static_dir = os.path.join(os.path.dirname(__file__), "static")
app.mount("/static", StaticFiles(directory=_static_dir, html=True), name="static")


@app.get("/")
def root():
    """Redirect to the chat UI."""
    return RedirectResponse(url="/static/index.html")


@app.get("/health")
def health():
    """Health check."""
    return {
        "service": "AI Co-Worker Engine",
        "status": "running",
        "personas": list(PERSONAS.keys()),
    }


@app.get("/personas")
def list_personas():
    """List all available NPC personas."""
    result = []
    for pid, p in PERSONAS.items():
        result.append({
            "id": pid,
            "name": p["name"],
            "title": p["title"],
            "role_summary": p["role_summary"],
        })
    return {"personas": result}


@app.post("/sessions", response_model=CreateSessionResponse)
def create_session(req: CreateSessionRequest):
    """Create a new simulation session for a persona."""
    if req.persona_id not in PERSONAS:
        raise HTTPException(404, f"Persona '{req.persona_id}' not found.")

    session = state_store.create_session(req.persona_id)
    return CreateSessionResponse(
        session_id=session.session_id,
        persona_id=session.persona_id,
        state=session,
    )


@app.get("/sessions/{session_id}")
def get_session(session_id: str):
    """Get the current state of a session."""
    session = state_store.get_session(session_id)
    if session is None:
        raise HTTPException(404, f"Session '{session_id}' not found.")
    return {"session": session.model_dump()}


@app.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest):
    """Send a message to an NPC and get a response.

    This is the main endpoint. It runs the full LangGraph pipeline:
    safety → analysis → progress → director → routing → RAG → tools → LLM → post-safety.
    """
    # Validate session exists
    session = state_store.get_session(req.session_id)
    if session is None:
        raise HTTPException(404, f"Session '{req.session_id}' not found. Create one first via POST /sessions.")

    # Validate persona exists
    if req.persona_id not in PERSONAS:
        raise HTTPException(404, f"Persona '{req.persona_id}' not found.")

    try:
        response = process_message(req.session_id, req.persona_id, req.user_message)
        return response
    except Exception as e:
        logger.error(f"Error processing message: {e}", exc_info=True)
        raise HTTPException(500, f"Internal error: {str(e)}")


@app.delete("/sessions/{session_id}")
def delete_session(session_id: str):
    """Delete a session."""
    deleted = state_store.delete_session(session_id)
    if not deleted:
        raise HTTPException(404, f"Session '{session_id}' not found.")
    return {"message": "Session deleted.", "session_id": session_id}
