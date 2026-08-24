import datetime
from sqlalchemy import Column, String, DateTime, Text
from app.database import Base


class Alert(Base):
    __tablename__ = "alerts"

    id = Column(String(50), primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    severity = Column(String(50), nullable=False)  # 'Critical' | 'Warning' | 'Info'
    area = Column(String(255), nullable=False)
    time = Column(String(50), nullable=False)  # '14:15 UTC'
    reach = Column(String(100), nullable=False)  # '12,450 / 15,000 Recipients'
    body = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
