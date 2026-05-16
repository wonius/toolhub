from sqlalchemy import Column, Integer, String, Text, Float, DateTime
from datetime import datetime
from app.database import Base

class ExecutionLog(Base):
    __tablename__ = "execution_logs"

    id = Column(Integer, primary_key=True)
    tool_id = Column(String, nullable=False)
    params = Column(Text)
    result = Column(Text)
    execution_time_ms = Column(Float)
    created_at = Column(DateTime, default=datetime.utcnow)