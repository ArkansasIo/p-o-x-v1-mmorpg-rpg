-- Postgres schema for POX MMORPG
CREATE TABLE users (
    id UUID PRIMARY KEY,
    username TEXT UNIQUE,
    email TEXT UNIQUE,
    password_hash TEXT,
    created_at BIGINT
);

CREATE TABLE characters (
    id UUID PRIMARY KEY,
    user_id UUID REFERENCES users(id),
    name TEXT UNIQUE,
    class_code TEXT,
    subclass_code TEXT,
    race_code TEXT,
    level INT,
    xp BIGINT,
    gold BIGINT,
    zone_id UUID,
    pos_x FLOAT,
    pos_y FLOAT,
    created_at BIGINT,
    updated_at BIGINT
);

-- Add more tables for items, inventory, equipment, monsters, quests, zones, universe, etc.
