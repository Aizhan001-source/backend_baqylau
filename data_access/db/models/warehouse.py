from sqlalchemy import (Column, String)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import uuid
from data_access.db.base import Base

class Warehouse(Base):
    __tablename__ = 'warehouse'
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(50), nullable=False)
    location = Column(String(250))
    capacity = Column(String(250))

    item = relationship("Item", back_populates="warehouse")