from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from app.services.telemetry_engine import manager

router = APIRouter(tags=["WebSocket"])


@router.websocket("/ws")
async def websocket_general_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        while True:
            await websocket.receive_text()
    except WebSocketDisconnect:
        manager.disconnect(websocket)


@router.websocket("/ws/telemetry/{drone_id}")
async def websocket_drone_telemetry(websocket: WebSocket, drone_id: str):
    await manager.connect(websocket, drone_id=drone_id)
    try:
        while True:
            await websocket.receive_text()
    except WebSocketDisconnect:
        manager.disconnect(websocket, drone_id=drone_id)
