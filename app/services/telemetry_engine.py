import asyncio
import json
import random
from typing import List, Dict, Any
from fastapi import WebSocket


class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)

    async def broadcast(self, message: Dict[str, Any]):
        disconnected = []
        for connection in self.active_connections:
            try:
                await connection.send_text(json.dumps(message))
            except Exception:
                disconnected.append(connection)
        for dead in disconnected:
            self.disconnect(dead)


manager = ConnectionManager()


class TelemetrySimulator:
    def __init__(self):
        self.drone_id = "DRONE-001"
        self.battery = 84
        self.altitude = 120
        self.speed = 45
        self.lat = 28.6139
        self.lng = 77.2090
        self.signal = 98
        self._task = None

    def start(self):
        if self._task is None or self._task.done():
            self._task = asyncio.create_task(self._simulation_loop())

    async def _simulation_loop(self):
        while True:
            await asyncio.sleep(2.5)
            # Subtle random telemetry fluctuations for realistic live feel
            self.lat += (random.random() - 0.5) * 0.0002
            self.lng += (random.random() - 0.5) * 0.0002
            self.speed = max(35, min(55, self.speed + random.randint(-2, 2)))
            self.altitude = max(100, min(140, self.altitude + random.randint(-1, 1)))
            self.signal = max(90, min(100, self.signal + random.randint(-1, 1)))

            payload = {
                "event": "telemetry_update",
                "drone_id": self.drone_id,
                "battery_pct": self.battery,
                "altitude_m": self.altitude,
                "speed_kmh": self.speed,
                "lat": round(self.lat, 4),
                "lng": round(self.lng, 4),
                "signal_pct": self.signal,
            }
            await manager.broadcast(payload)


telemetry_simulator = TelemetrySimulator()
