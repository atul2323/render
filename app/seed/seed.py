import asyncio
from sqlalchemy import select
from app.database import AsyncSessionLocal, init_db
from app.models import (
    Alert,
    Camp,
    Unit,
    Incident,
    Drone,
    Mission,
    Detection,
    WaterLevel,
    InundationMilestone,
    MeteoTelemetry,
)


async def seed_data():
    print("Initializing database tables...")
    await init_db()

    async with AsyncSessionLocal() as session:
        # Check if already seeded
        existing_alerts = await session.execute(select(Alert))
        if existing_alerts.scalars().first():
            print("Database already seeded with initial data. Skipping.")
            return

        print("Seeding database with Sky Guardian ground truth records...")

        # 1. Seed Alerts (Matching EmergencyAlertManagement.tsx)
        alerts = [
            Alert(
                id="ALT-1092",
                title="Flash Flood Warning - Evacuate Zone 4",
                severity="Critical",
                area="Lower Basin / Sectors 11-14",
                time="14:15 UTC",
                reach="12,450 / 15,000 Recipients",
                body="Immediate evacuation order issued for all residents within 500m of Lower Basin Riverbank due to rapid water surge.",
            ),
            Alert(
                id="ALT-1091",
                title="Road Inundation Advisory",
                severity="Warning",
                area="Sector 4 Highway Overpass",
                time="13:40 UTC",
                reach="3,200 / 3,500 Recipients",
                body="Highway 4 impassable due to 1.2m water level. Heavy vehicular traffic diverted to Northern Ridge Bypass.",
            ),
            Alert(
                id="ALT-1090",
                title="Water & Ration Supply Restored",
                severity="Info",
                area="Camp Alpha Primary Shelter",
                time="11:20 UTC",
                reach="800 / 800 Recipients",
                body="Fresh potable drinking water and emergency ration distribution is now active at Sector 14 Shelter.",
            ),
        ]
        session.add_all(alerts)

        # 2. Seed Relief Camps (Matching ReliefCampsOversight.tsx)
        camps = [
            Camp(
                id="camp-1",
                name="Sector 14 Shelter",
                location="North District School",
                status="Critical",
                occupancy=950,
                capacity=1000,
                food_days="1 Day",
                food_critical=True,
                water_days="2 Days",
                water_critical=True,
                meds_status="Low",
                personnel=24,
            ),
            Camp(
                id="camp-2",
                name="Riverside High School",
                location="West Bank Zone",
                status="Warning",
                occupancy=410,
                capacity=500,
                food_days="5 Days",
                food_critical=False,
                water_days="4 Days",
                water_critical=False,
                meds_status="Ok",
                personnel=12,
            ),
            Camp(
                id="camp-3",
                name="Camp Bravo",
                location="South Hills Stadium",
                status="Stable",
                occupancy=450,
                capacity=1000,
                food_days="10+ Days",
                food_critical=False,
                water_days="10+ Days",
                water_critical=False,
                meds_status="Ok",
                personnel=30,
            ),
        ]
        session.add_all(camps)

        # 3. Seed Rescue Units (Matching RescueCoordination.tsx)
        units = [
            Unit(
                id="U-01",
                name="NDRF Team Alpha",
                type="Special Rescue Squad",
                location="Sector 12 (North)",
                status="En Route",
                personnel=8,
            ),
            Unit(
                id="U-02",
                name="Boat Unit 03",
                type="Zodiac Swiftwater",
                location="Riverbend District",
                status="On Site",
                personnel=4,
            ),
            Unit(
                id="U-03",
                name="Medical Response 1",
                type="Paramedic Mobile",
                location="Camp Bravo Base",
                status="Available",
                personnel=6,
            ),
            Unit(
                id="U-04",
                name="Air Recon Wing 2",
                type="Drone & Helicopter Hub",
                location="Sector 4 Airfield",
                status="On Site",
                personnel=5,
            ),
        ]
        session.add_all(units)

        # 4. Seed Incident Records (Matching IncidentRecords.tsx)
        incidents = [
            Incident(
                id="INC-2023-1027-01",
                date="2023-10-27 14:45 UTC",
                sector="Sector 12 (North Riverbank)",
                type="Flash Flood & Breach",
                severity="Critical",
                victims=7,
                status="Under Action",
            ),
            Incident(
                id="INC-2023-1027-02",
                date="2023-10-27 12:15 UTC",
                sector="Highway 4 Overpass",
                type="Submerged Arterial Road",
                severity="Warning",
                victims=0,
                status="Under Action",
            ),
            Incident(
                id="INC-2023-1026-08",
                date="2023-10-26 19:30 UTC",
                sector="Sector 14 Residential Block",
                type="Power Grid Failure & Flooding",
                severity="Warning",
                victims=12,
                status="Resolved",
            ),
            Incident(
                id="INC-2023-1026-05",
                date="2023-10-26 10:00 UTC",
                sector="East River Dam Approach",
                type="Levee Seepage Risk",
                severity="Moderate",
                victims=0,
                status="Archived",
            ),
        ]
        session.add_all(incidents)

        # 5. Seed Drone & Missions (Matching DroneMissionControl.tsx)
        drone = Drone(
            id="DRONE-001",
            name="Alpha Recon 1",
            battery_pct=84,
            altitude_m=120,
            speed_kmh=45,
            lat=28.6139,
            lng=77.2090,
            signal_pct=98,
            status="Active",
            target_area="Sector 12",
        )
        session.add(drone)

        missions = [
            Mission(
                id="MISSION-DRONE-001",
                drone_id="DRONE-001",
                title="Sector 12 Aerial Reconnaissance & Telemetry",
                target_area="Riverbend District",
                status="Active Mission",
                assigned_time="13:45 UTC",
                waypoints_completed=14,
                waypoints_total=16,
            ),
            Mission(
                id="MISSION-DRONE-002",
                drone_id="DRONE-001",
                title="Sector 14 Survey",
                target_area="Sector 14",
                status="Scheduled",
                assigned_time="15:00 UTC",
                waypoints_completed=0,
                waypoints_total=12,
            ),
            Mission(
                id="MISSION-DRONE-003",
                drone_id="DRONE-001",
                title="East Bridge Inspection",
                target_area="East Bridge",
                status="Pending Approval",
                assigned_time="16:00 UTC",
                waypoints_completed=0,
                waypoints_total=8,
            ),
            Mission(
                id="MISSION-DRONE-004",
                drone_id="DRONE-001",
                title="Relief Camp Bravo Perimeter",
                target_area="Relief Camp Bravo",
                status="Scheduled",
                assigned_time="16:30 UTC",
                waypoints_completed=0,
                waypoints_total=10,
            ),
        ]
        session.add_all(missions)

        # 6. Seed Detections (Matching DetectionAnalysisWorkspace.tsx)
        detection = Detection(
            id="DET-001",
            mission_id="MISSION-DRONE-001",
            victims_count=7,
            boats_count=2,
            vehicles_count=4,
            obstacles_count=3,
            water_coverage_pct=68,
            submerged_roads=3,
            road_blockages=2,
            ai_model="YOLOv8-Disaster-v4.2",
            confidence_pct=92.8,
        )
        session.add(detection)

        # 7. Seed Water Levels (Matching FloodProgressionPrediction.tsx)
        water_levels = [
            WaterLevel(id="wl-1", sector="Sector 7", timestamp="00:00", level_m=1.2, is_predicted=False),
            WaterLevel(id="wl-2", sector="Sector 7", timestamp="04:00", level_m=1.5, is_predicted=False),
            WaterLevel(id="wl-3", sector="Sector 7", timestamp="08:00", level_m=2.1, is_predicted=False),
            WaterLevel(id="wl-4", sector="Sector 7", timestamp="12:00", level_m=2.8, is_predicted=False),
            WaterLevel(id="wl-5", sector="Sector 7", timestamp="14:30", level_m=3.2, is_predicted=False),
            WaterLevel(id="wl-6", sector="Sector 7", timestamp="16:00", level_m=3.7, is_predicted=True),
            WaterLevel(id="wl-7", sector="Sector 7", timestamp="20:00", level_m=4.2, is_predicted=True),
            WaterLevel(id="wl-8", sector="Sector 7", timestamp="00:00+1", level_m=4.5, is_predicted=True),
        ]
        session.add_all(water_levels)

        # 8. Seed Inundation Milestones (Matching FloodProgressionPrediction.tsx)
        milestones = [
            InundationMilestone(
                id="ms-1",
                time="15:00",
                title="Sector 7 Flood Barrier Breach",
                description="Water predicted to exceed levee height by 0.3m. Immediate sector evacuation recommended.",
                severity="CRITICAL",
            ),
            InundationMilestone(
                id="ms-2",
                time="16:30",
                title="Main St Submersion Risk",
                description="Projected 0.5m standing water on primary arterial route. Reroute emergency vehicles.",
                severity="WARNING",
            ),
            InundationMilestone(
                id="ms-3",
                time="20:00",
                title="Secondary Levee Stress Test",
                description="Peak flow expected at North Dam. Structural integrity monitoring recommended.",
                severity="MONITOR",
            ),
        ]
        session.add_all(milestones)

        # 9. Seed Meteo Telemetry
        meteo = MeteoTelemetry(
            id="meteo-sec7",
            sector="Sector 7",
            rainfall_mm=45.0,
            river_discharge_m3s=12000,
            soil_saturation_pct=95,
            breach_likelihood_pct=87,
            evacuation_required_pct=92,
            power_grid_failure_pct=45,
        )
        session.add(meteo)

        await session.commit()
        print("Database seeded successfully with all initial records!")


if __name__ == "__main__":
    asyncio.run(seed_data())
