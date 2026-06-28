from sqlalchemy import Column, String, Text, DateTime
from sqlalchemy.sql import func
from app.database import Base


class Reading(Base):
    __tablename__ = "readings"

    id = Column(String, primary_key=True, index=True)
    question = Column(Text, nullable=False)
    spread_id = Column(String, nullable=False)
    spread_name = Column(String, nullable=False)
    cards_json = Column(Text, nullable=False)
    interpretation_json = Column(Text, nullable=True)
    status = Column(String, nullable=False, default="processing")
    created_at = Column(DateTime, server_default=func.now(), nullable=False)
    completed_at = Column(DateTime, nullable=True)
