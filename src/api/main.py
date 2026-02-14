# FastAPI entrypoint
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "POX MMORPG API root"}
