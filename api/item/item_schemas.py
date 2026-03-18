from pydantic import BaseModel, Field
from uuid import UUID

class WerehouseCreate(BaseModel):
    title: str =Field(
        min_length=2,
        max_length=100
    )

    quantity:int = Field(
        min_length=1,
        max_length=100,
    )

class ItemRead(BaseModel):
    id: UUID
    title: str
    quantity: float
    warehouse_id: UUID

    class Config:
        from_attributes = True
