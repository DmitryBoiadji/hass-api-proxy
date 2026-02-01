# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Home Assistant API Proxy - a lightweight FastAPI service that exposes Home Assistant API for a limited set of entities using wildcard patterns.

## Development Commands

```bash
# Install dependencies
pip install -r requirements.txt

# Run locally
uvicorn main:app --reload --port 8122

# Run with Docker
docker compose up -d
```

## Architecture

Single-file FastAPI application (`main.py`) that:
- Proxies requests to Home Assistant API using httpx
- Filters entities based on wildcard patterns (fnmatch) from `ALLOWED_ENTITIES` env var
- Exposes read-only GET endpoints for entity states

Configuration via environment variables: `HASS_URL`, `HASS_TOKEN`, `ALLOWED_ENTITIES`.
