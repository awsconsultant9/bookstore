from .base import Base
from sqlalchemy import Column, Integer, String, DateTime
import uuid
from datetime import datetime
from sqlalchemy.dialects.postgresql import UUID


class User(Base):
    __tablename__ = "users"
    id = Column(UUID(as_uuid=True), default=uuid.uuid4, primary_key=True)
    name = Column(String, nullable=False)
    email = Column(String, nullable=False, unique=True)
    created_at = Column(DateTime,default=datetime.utcnow)

