from sqlalchemy import (Column, String, NUMERIC, ForeignKey)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import uuid
from sqlalchemy.sql import func
from data_access.db.base import Base

class Item(Base):
    __tablename__ = 'items' 

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    title = Column(String(50), nullable=False)

    quantity = Column(NUMERIC(10, 2), nullable=False)

    warehouse_id = Column(UUID(as_uuid=True), ForeignKey("warehouse.id"))

    warehouse = relationship("Warehouse", back_populates="item")