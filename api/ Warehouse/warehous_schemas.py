from pydantic import BaseModel,  Field
from uuid import UUID
from typing import List, Optional
from api.item.item_schemas import ItemRead

class WerehouseCreate(BaseModel):
    name: str =Field(
        min_length=2,
        max_length=100
    )

    location:str = Field(
        min_length=1,
        max_length=100,
    )

    capacity:str = Field(
        min_length=1,
        max_length=100,
    )

class WerehouseRead(BaseModel):
    id: UUID
    name: str
    location: str
    capacity:str
    item: Optional[List[ItemRead]] = []  

    class Config:
        from_attributes = True

