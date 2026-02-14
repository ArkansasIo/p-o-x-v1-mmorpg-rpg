# Universe seed generator for MVP
sectors = [
    {"id": "sector-1", "name": "Alpha", "coord_x": 0, "coord_y": 0, "security_level": 80, "description": "Core sector."},
    {"id": "sector-2", "name": "Beta", "coord_x": 1, "coord_y": 0, "security_level": 60, "description": "Outer rim."},
    {"id": "sector-3", "name": "Gamma", "coord_x": 0, "coord_y": 1, "security_level": 40, "description": "Frontier."},
    {"id": "sector-4", "name": "Delta", "coord_x": 1, "coord_y": 1, "security_level": 20, "description": "Wilds."}
]

star_systems = [
    {"id": "sys-1", "sector_id": "sector-1", "name": "Solara", "coord_x": 0, "coord_y": 0, "faction_control": "Federation", "discovery_level": "KNOWN", "data": {}},
    # ... Add 9 more systems
]

# ... Add planets, moons, zones, POIs, travel nodes/edges

def seed_universe():
    # Insert universe data into Postgres
    from src.db.session import SessionLocal
    session = SessionLocal()
    # Example: Insert sectors
    for sector in sectors:
        session.execute("INSERT INTO sectors (id, name, coord_x, coord_y, security_level, description) VALUES (:id, :name, :coord_x, :coord_y, :security_level, :description)", sector)
    session.commit()
