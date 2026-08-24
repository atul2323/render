import asyncio
import random
from typing import Dict, List
from fastapi import WebSocket


class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []
        self.drone_subscriptions: Dict[str, List[WebSocket]] = {}

    async def connect(self, websocket: WebSocket, drone_id: str = None):
        await websocket.accept()
        self.active_connections.append(websocket)
        if drone_id:
            if drone_id not in self.drone_subscriptions:
                self.drone_subscriptions[drone_id] = []
            self.drone_subscriptions[drone_id].append(websocket)

    def disconnect(self, websocket: WebSocket, drone_id: str = None):
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)
        if drone_id and drone_id in self.drone_subscriptions:
            if websocket in self.drone_subscriptions[drone_id]:
                self.drone_subscriptions[drone_id].remove(websocket)

    async def broadcast_alert(self, message: dict):
        for connection in list(self.active_connections):
            try:
                await connection.send_json(message)
            except Exception:
                pass

    async def broadcast_drone_telemetry(self, drone_id: str, telemetry: dict):
        targets = self.drone_subscriptions.get(drone_id, [])
        for ws in list(targets):
            try:
                await ws.send_json(telemetry)
            except Exception:
                pass


manager = ConnectionManager()


class TelemetrySimulator:
    def __init__(self):
        self._running = False
        self._task = None

    def start(self):
        if not self._running:
            self._running = True
            self._task = asyncio.create_task(self._simulate_loop())

    async def _simulate_loop(self):
        lat = 28.6139
        lng = 77.2090
        battery = 84
        altitude = 120.0
        speed = 14.2

        while self._running:
            try:
                await asyncio.sleep(2.5)
                # Small random walk
                lat += (random.random() - 0.5) * 0.0005
                lng += (random.random() - 0.5) * 0.0005
                speed = round(14.0 + random.random() * 2.0, 1)
                altitude = round(118.0 + random.random() * 4.0, 1)
                battery = max(15, battery - 1 if random.random() < 0.1 else battery)

                packet = {
                    "event": "telemetry_update",
                    "drone_id": "DRONE-001",
                    "battery": battery,
                    "altitude": altitude,
                    "speed": speed,
                    "lat": round(lat, 6),
                    "lng": round(lng, 6),
                    "gps_status": "LOCKED (14 SAT)",
                    "signal": "98%",
                    "storage": "42% (64GB)",
                    "mode": "AUTONOMOUS",
                }

                await manager.broadcast_drone_telemetry("DRONE-001", packet)
            except asyncio.CancelledError:
                break
            except Exception as e:
                print(f"[Telemetry Error] {e}")


telemetry_simulator = TelemetrySimulator()
