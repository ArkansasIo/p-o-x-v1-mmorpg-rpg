# Architecture Overview

## Backend
- FastAPI REST API
- WebSocket for realtime events
- PostgreSQL (persistent data)
- SQLAlchemy ORM
- Redis (planned for sessions/presence)

## Game Logic
- Modular Python: combat, stats, AI, inventory, quests, party, guild
- Deterministic combat engine
- Universe: sectors, systems, celestial bodies, travel

## Client
- Python GUI (pygame, PySide6 optional)
- Connects via REST/WebSocket

## Data Model
- Characters, items, inventory, equipment, quests, monsters, NPCs, zones, universe
- Universe: sectors, star systems, planets, moons, POIs, travel nodes/edges

## API Endpoints
- /v1/characters, /v1/party, /v1/guilds, /v1/zones, /v1/instances, /v1/quests
- WebSocket: /v1/zones/{id}/ws, /v1/instances/{id}/ws

## Content Pipeline
- Content generator: seed 100 items, monsters, NPCs, quests
- Universe seeding: sectors, systems, planets, moons, zones, POIs

## Security
- JWT tokens
- Rate limits
- Server-authoritative movement/combat

## Extensibility
- Modular game logic
- Data-driven content
- Universe and content versioning
