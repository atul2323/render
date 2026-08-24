# Sky Guardian — FastAPI Backend & Telemetry Engine

Production-grade FastAPI backend for the Sky Guardian Flood Disaster Intelligence & Operations Platform.

---

## Tech Stack
- **Framework**: FastAPI (Python 3.11+)
- **Database**: PostgreSQL with asyncpg & SQLAlchemy 2.0 (Async)
- **Migrations**: Alembic
- **Validation**: Pydantic v2
- **Real-Time**: WebSockets (Telemetry & Broadcast engine)

---

## Project Structure
```
backend/
├── alembic/              # Database migrations
│   ├── env.py
│   └── versions/
├── app/
│   ├── models/           # SQLAlchemy ORM models
│   ├── schemas/          # Pydantic v2 schemas (camelCase-aligned with frontend)
│   ├── routers/          # API endpoints (REST & WebSocket)
│   ├── services/         # Telemetry simulation & WS Connection Manager
│   ├── seed/             # Database seeder with exact frontend mock data
│   ├── config.py         # App settings & CORS configuration
│   ├── database.py       # Async SQLAlchemy engine & session factory
│   └── main.py           # FastAPI entry point
├── docker-compose.yml    # PostgreSQL container definition
├── requirements.txt      # Pinned Python dependencies
└── .env                  # Environment configuration
```

---

## Getting Started (Local Setup)

### 1. Start PostgreSQL with Docker
```bash
cd backend
docker-compose up -d
```

### 2. Create and Activate Virtual Environment
```bash
python -m venv .venv

# On Windows (PowerShell):
.venv\Scripts\activate

# On Linux/macOS:
source .venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Seed the Database
Populate all initial records (Alerts, Camps, Units, Incidents, Detections, Telemetry):
```bash
python -m app.seed.seed
```

### 5. Start the Server
```bash
uvicorn app.main:app --reload --port 8000
```

---

## API Endpoints & Documentation

Once the server is running, visit:
- **Interactive Swagger UI**: [http://localhost:8000/docs](http://localhost:8000/docs)
- **ReDoc UI**: [http://localhost:8000/redoc](http://localhost:8000/redoc)
- **Health Check**: [http://localhost:8000/health](http://localhost:8000/health)

### Summary of REST Routes:
| Method | Path | Description |
|---|---|---|
| `GET` | `/api/dashboard/stats` | Water coverage, victims, blockages, boats |
| `GET` | `/api/dashboard/resources` | Field resources (boats, jackets, trauma kits) |
| `GET` | `/api/alerts` | Filterable list of emergency broadcasts |
| `POST` | `/api/alerts` | Dispatch emergency alert & broadcast over WS |
| `GET` | `/api/camps` | Relief camps status & rations capacity |
| `POST` | `/api/camps` | Register new relief camp |
| `GET` | `/api/units` | Rescue squads, boats, paramedic units |
| `PATCH`| `/api/units/{id}` | Update unit status / Dispatch |
| `GET` | `/api/incidents` | Incident records with search & severity filters |
| `POST` | `/api/incidents` | Create new incident |
| `GET` | `/api/missions` | Drone missions list & queue |
| `GET` | `/api/missions/{id}/telemetry` | Live drone telemetry snapshot |
| `GET` | `/api/detections` | AI vision detections summary |
| `GET` | `/api/flood/water-levels` | 24h actual + 12h predicted water levels |
| `GET` | `/api/flood/predictions` | Projected inundation milestones |
| `GET` | `/api/flood/meteo` | Meteorological telemetry (rainfall, discharge) |
| `GET` | `/api/reports/latest` | Aggregated Situation Report (SitRep) |

### WebSocket Endpoints:
- `ws://localhost:8000/ws` — General live events & telemetry stream
- `ws://localhost:8000/ws/telemetry/{drone_id}` — Drone-specific telemetry stream
