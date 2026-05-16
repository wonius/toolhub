from sqlalchemy import Column, String, Text, Boolean
from app.database import Base

class ToolModel(Base):
    __tablename__ = "tools"

    id = Column(String, primary_key=True)
    name = Column(String, nullable=False)
    description = Column(Text)
    category = Column(String, nullable=False)
    input_schema = Column(Text)
    output_schema = Column(Text)
    is_active = Column(Boolean, default=True)