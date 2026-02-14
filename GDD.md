# Game Design Document (GDD)

## Overview
POX MMORPG is a Python-based massively multiplayer online RPG inspired by Hasbro’s P-O-X. Players build modular companions, explore a persistent universe, and engage in PvE/PvP combat.

## Core Systems
- **Accounts & Characters:** Secure login, persistent profiles, 9 classes, 27 subclasses, 9 races.
- **Companion/Infector:** Assemble from head/body/tail parts, derive stats/abilities, set bonuses.
- **Inventory & Equipment:** 12 slots, stackable items, loot, vendors.
- **Quests & Progression:** 100 quests, XP, levels (1–150), skill points, talent trees.
- **Combat Engine:** Deterministic, server-authoritative, status effects, skills, abilities.
- **Party & Guild:** Group play, roles, chat, guild management.
- **Zones & Universe:** 4 sectors, 10 systems, planets, moons, biomes, POIs, dungeons, raids, trials.
- **Enemy AI:** FSM for monsters, boss phases, world bosses.
- **PvE & PvP:** Arena, world bosses, damage/healing/CC multipliers.

## Architecture
- **Backend:** FastAPI REST + WebSocket, PostgreSQL, SQLAlchemy, Redis (planned).
- **Game Logic:** Modular Python, deterministic combat, AI, loot, universe.
- **Client:** Python GUI (pygame, PySide6 optional).

## Content Scope
- 100 items, 100 monsters, 100 NPCs, 100 quests
- 10 zones, 10 dungeons, 2 raids, 5 trials
- Universe: sectors, systems, planets, moons, POIs

## Progression & Stats
- Primary: STR, DEX, INT, VIT, WIS, LUK
- Derived: HP_MAX, MP_MAX, ATK_P, ATK_M, DEF_P, DEF_M, ACC, EVA, CRIT_CHANCE, CRIT_MULT, HASTE, MOVE_SPEED, TENACITY
- Level cap: 150

## Combat
- Tab-target/cooldown-based and action combat
- Deterministic damage, mitigation, status effects
- PvE/PvP modifiers

## Universe & Travel
- Sectors, star systems, planets, moons
- Interstellar travel: ships, stargates, hazards
- POIs: cities, dungeons, raids, trials, world boss altars

## Social & MMO
- Party, guild, chat, presence
- Vendor, quest giver, trainer NPCs

## Development Milestones
1. Backend scaffold, DB schema
2. Game logic: combat, AI, inventory
3. Universe seeding, content generator
4. GUI client MVP
5. Feature expansion: party, guild, dungeons, raids

## License & Legal
Original Python code, no proprietary P-O-X assets/code. Open for extension.
