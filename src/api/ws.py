# WebSocket event handling for realtime
from fastapi import WebSocket

async def zone_ws(websocket: WebSocket, zone_id: str):
    await websocket.accept()
    await websocket.send_text(f"Connected to zone {zone_id}")
    try:
        while True:
            data = await websocket.receive_text()
            # Parse and handle movement, chat, combat events
            await websocket.send_text(f"Echo: {data}")
    except Exception:
        await websocket.close()
