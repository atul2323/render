from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from app.services.telemetry_engine import manager

router = APIRouter(tags=["WebSocket"])


@router.websocket("/ws")
@router.websocket("/ws/events")
async def websocket_events_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        while True:
            # Keep connection alive, listen for any client messages or pings
            data = await websocket.receive_text()
            # Echo or acknowledge if client sends ping
            if data == "ping":
                await websocket.send_text('{"event": "pong"}')
    except WebSocketDisconnect:
        manager.disconnect(websocket)
    except Exception:
        manager.disconnect(websocket)


@router.websocket("/ws/telemetry/{drone_id}")
async def websocket_drone_telemetry_endpoint(websocket: WebSocket, drone_id: str):
    await manager.connect(websocket)
    try:
        while True:
            data = await websocket.receive_text()
            if data == "ping":
                await websocket.send_text('{"event": "pong"}')
    except WebSocketDisconnect:
        manager.disconnect(websocket)
    except Exception:
        manager.disconnect(websocket)
