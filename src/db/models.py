# Database models (Postgres ORM)
from sqlalchemy import Column, Integer, String, JSON, ForeignKey, BigInteger, Float
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class User(Base):
    __tablename__ = 'users'
    id = Column(String, primary_key=True)
    username = Column(String, unique=True)
    email = Column(String, unique=True)
    password_hash = Column(String)
    created_at = Column(BigInteger)

class Character(Base):
    __tablename__ = 'characters'
    id = Column(String, primary_key=True)
    user_id = Column(String, ForeignKey('users.id'))
    name = Column(String, unique=True)
    class_code = Column(String)
    subclass_code = Column(String)
    race_code = Column(String)
    level = Column(Integer)
    xp = Column(BigInteger)
    gold = Column(BigInteger)
    zone_id = Column(String)
    pos_x = Column(Float)
    pos_y = Column(Float)
    created_at = Column(BigInteger)
    updated_at = Column(BigInteger)

# ... Add more models for items, inventory, equipment, monsters, quests, zones, universe, etc.
