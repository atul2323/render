import os
import sys
import asyncio
from datetime import datetime

# Ensure root of backend is in sys.path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from app.database import AsyncSessionLocal, init_db
from app.models import Alert, ReliefCamp, RescueUnit, Incident, Drone, DroneMission


async def seed_database():
    print("[Seed] Initializing database tables...")
    await init_db()

    async with AsyncSessionLocal() as session:
        # 1. Seed Alerts
        alerts = [
            Alert(
                id="ALT-001",
                title="Severe Inundation Warning — Yamuna Basin Sector 4",
                severity="critical",
                area="Sector 4 (North Riverbank)",
                body="Water level exceeded 208.5m mark. Extreme current velocity observed. High risk of breach.",
                timestamp=datetime.utcnow(),
                channels=["SMS Broadcast", "CAP Siren"],
            ),
            Alert(
                id="ALT-002",
                title="Critical Road Submersion — Highway 4 Corridor",
                severity="severe",
                area="Sector 7 (East Corridor)",
                body="Major intersection submerged under 0.8m flowing water. Route impassable for light vehicles.",
                timestamp=datetime.utcnow(),
                channels=["NDRF Dispatch", "Traffic Advisory"],
            ),
            Alert(
                id="ALT-003",
                title="Relief Camp Alpha Capacity at 94%",
                severity="moderate",
                area="Sector 14 (Shelter Zone)",
                body="Camp Alpha approaching maximum occupancy. Food reserves remaining: 4 days. Redirecting evacuees.",
                timestamp=datetime.utcnow(),
                channels=["Internal Ops", "Supply Chain"],
            ),
        ]
        for a in alerts:
            merged = await session.merge(a)
            session.add(merged)

        # 2. Seed Relief Camps
        camps = [
            ReliefCamp(
                id="CAMP-01",
                name="Camp Alpha (Sec 14)",
                location="Sector 14 Sports Complex",
                status="Critical",
                occupancy=470,
                capacity=500,
                food_days=4,
                food_critical=True,
                water_days=3,
                water_critical=True,
                meds_status="Low",
                lat=28.6145,
                lng=77.2100,
            ),
            ReliefCamp(
                id="CAMP-02",
                name="Camp Bravo (Sec 9)",
                location="Sector 9 Community Center",
                status="Normal",
                occupancy=280,
                capacity=600,
                food_days=8,
                food_critical=False,
                water_days=6,
                water_critical=False,
                meds_status="Adequate",
                lat=28.6120,
                lng=77.2050,
            ),
            ReliefCamp(
                id="CAMP-03",
                name="Camp Charlie (Sec 2)",
                location="Sector 2 Government School",
                status="Normal",
                occupancy=150,
                capacity=400,
                food_days=10,
                food_critical=False,
                water_days=9,
                water_critical=False,
                meds_status="Adequate",
                lat=28.6180,
                lng=77.2150,
            ),
        ]
        for c in camps:
            merged = await session.merge(c)
            session.add(merged)

        # 3. Seed Rescue Units
        units = [
            RescueUnit(id="U-01", name="NDRF Team Alpha", type="Special Rescue Squad", location="Sector 12 (North)", status="En Route", personnel=8),
            RescueUnit(id="U-02", name="SDRF Medical Unit 3", type="Medical Evac Unit", location="Sector 7 (East Bridge)", status="On Site", personnel=4),
            RescueUnit(id="U-03", name="Civil Defense Boat 02", type="Amphibious Response", location="Sector 4 (Riverbank)", status="Available", personnel=6),
            RescueUnit(id="U-04", name="Army Aviation Unit", type="Aviation Rescue Team", location="Airbase Standby", status="Available", personnel=4),
        ]
        for u in units:
            merged = await session.merge(u)
            session.add(merged)

        # 4. Seed Incidents
        incidents = [
            Incident(id="INC-8921", title="7 Stranded on Rooftop", sector="Sector 12 (North)", severity="Critical", status="Active", assigned_team="NDRF Team Alpha", victims=7),
            Incident(id="INC-8919", title="Submerged Ambulance Trapped", sector="Sector 7 (East Bridge)", severity="High", status="Dispatched", assigned_team="SDRF Medical Unit 3", victims=2),
            Incident(id="INC-8915", title="Embankment Wall Breach (Minor)", sector="Sector 4 (Riverbank)", severity="Medium", status="Active", assigned_team="Civil Defense Boat 02", victims=0),
            Incident(id="INC-8908", title="Power Transformer Submerged", sector="Sector 9 Substation", severity="Low", status="Resolved", assigned_team="Grid Team 1", victims=0),
        ]
        for inc in incidents:
            merged = await session.merge(inc)
            session.add(merged)

        # 5. Seed Drone & Missions
        drone = Drone(id="DRONE-001", name="SkyGuardian Drone Alpha", status="Active", battery=84, altitude=120.0, speed=14.2)
        merged_drone = await session.merge(drone)
        session.add(merged_drone)

        missions = [
            DroneMission(id="MSN-01", drone_id="DRONE-001", title="Sector 12 North Survey", sector="Sector 12", status="Active", scheduled_time="14:30", detections_count=7, battery=84, altitude=120.0, speed=14.2, eta="18 mins"),
            DroneMission(id="MSN-02", drone_id="DRONE-002", title="Sector 7 Bridge Assessment", sector="Sector 7", status="Scheduled", scheduled_time="15:15", detections_count=2, battery=100, altitude=100.0, speed=16.0, eta="32 mins"),
            DroneMission(id="MSN-03", drone_id="DRONE-003", title="Embankment Inspection", sector="Sector 4", status="Completed", scheduled_time="12:00", detections_count=0, battery=45, altitude=150.0, speed=12.0, eta="Finished"),
        ]
        for m in missions:
            merged = await session.merge(m)
            session.add(merged)

        await session.commit()
        print("[Seed] Database successfully populated with initial data.")


if __name__ == "__main__":
    asyncio.run(seed_database())
