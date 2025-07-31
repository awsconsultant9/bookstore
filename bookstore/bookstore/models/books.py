from .base import Base

import uuid
from sqlalchemy import Column, Integer, String, DateTime, Numeric
from sqlalchemy.dialects.postgresql import UUID

class Book(Base):
    __tablename__ = "books"

    id = Column(UUID(as_uuid=True), default=uuid.uuid4, primary_key=True)
    title = Column(String, nullable=False)
    author = Column(String, nullable=False)
    price = Column(Numeric(10,2), nullable=False)
    stock = Column(Integer, nullable=False)