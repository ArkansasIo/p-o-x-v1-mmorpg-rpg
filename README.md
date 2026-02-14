# POX MMORPG

A modern Python MMORPG inspired by Hasbro’s P-O-X (2001), featuring modular creature builds, persistent world, RPG/MMO mechanics, and universe exploration.

## Features
- Accounts, characters, progression (XP, levels, classes, subclasses, races)
- Inventory, equipment (12 slots), loot, vendors
- Quests, party, guild, chat
- Zones, biomes, dungeons, raids, trials
- Universe: sectors, star systems, planets, moons, POIs, interstellar travel
- Deterministic combat engine, status effects, skills, abilities
- Companion/Infector system (head/body/tail modular builds)
- PvE, PvP, world bosses, enemy AI
- Python GUI client (pygame)

## Architecture
- FastAPI REST + WebSocket backend
- PostgreSQL for persistence, SQLAlchemy ORM
- Redis for realtime state (planned)
- Modular game logic (combat, AI, loot, universe)
- Client: Python GUI (pygame, PySide6 optional)

## Setup
1. Install dependencies:
   ```bash
   pip install fastapi uvicorn sqlalchemy pygame
   ```
2. Start API server:
   ```bash
   uvicorn src.api.main:app --reload --host 0.0.0.0 --port 8000
   ```
3. Run GUI client:
   ```bash
   python3 -m src.client.main
   ```

## Folder Structure
- `src/api/` - FastAPI endpoints, WebSocket
- `src/game/` - Game logic: combat, stats, AI, inventory, quests, etc.
- `src/db/` - Database models, session, schema
- `src/universe/` - Universe, sectors, systems, celestial bodies, travel
- `src/client/` - GUI client (pygame)
- `src/utils/` - Utilities, content generator

## Universe & Content
- 4 sectors, 10 star systems, 25 planets, 40 moons
- 10 zones, 10 dungeons, 2 raids, 5 trials
- 100 items, 100 monsters, 100 NPCs, 100 quests

## Development
- Game logic and features are modular and extensible
- See `src/game/` for combat, AI, inventory, party, guild, etc.
- Universe and content seeding in `src/universe/seed.py` and `src/utils/content_gen.py`

## License
Original code is open for extension. No proprietary P-O-X assets/code included.