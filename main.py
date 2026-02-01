import os
from fnmatch import fnmatch

import httpx
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Home Assistant API Proxy")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET"],
    allow_headers=["*"],
)

HASS_URL = os.getenv("HASS_URL", "http://homeassistant.local:8123")
HASS_TOKEN = os.getenv("HASS_TOKEN", "")
ALLOWED_PATTERNS = [
    e.strip() for e in os.getenv("ALLOWED_ENTITIES", "").split(",") if e.strip()
]


def get_headers():
    return {"Authorization": f"Bearer {HASS_TOKEN}"}


def is_entity_allowed(entity_id: str) -> bool:
    return any(fnmatch(entity_id, pattern) for pattern in ALLOWED_PATTERNS)


@app.get("/")
async def root():
    return {"status": "ok", "allowed_patterns": ALLOWED_PATTERNS}


@app.get("/api/states")
async def get_all_states():
    """Get states of all allowed entities."""
    async with httpx.AsyncClient() as client:
        resp = await client.get(f"{HASS_URL}/api/states", headers=get_headers())
        if resp.status_code != 200:
            raise HTTPException(status_code=resp.status_code, detail="HASS API error")
        states = resp.json()
    return [s for s in states if is_entity_allowed(s["entity_id"])]


@app.get("/api/states/{entity_id:path}")
async def get_state(entity_id: str):
    """Get state of a single entity."""
    if not is_entity_allowed(entity_id):
        raise HTTPException(status_code=403, detail="Entity not allowed")
    async with httpx.AsyncClient() as client:
        resp = await client.get(
            f"{HASS_URL}/api/states/{entity_id}", headers=get_headers()
        )
        if resp.status_code != 200:
            raise HTTPException(status_code=resp.status_code, detail="HASS API error")
        return resp.json()
