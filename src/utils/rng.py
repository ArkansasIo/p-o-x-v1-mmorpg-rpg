# Deterministic RNG utilities
import hashlib

def seeded_rng(seed, step):
    h = hashlib.sha256(f"{seed}:{step}".encode()).hexdigest()
    return int(h[:8], 16)
