from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from data_access.db.models.warehouse import Warehouse


class WarehouseRepository(
    def __init__(self, db : AsyncSession):
    self.db =db

    async def get_all(self) -> List[Warehouse]:
    result = await self.db.execute(select())
)
    
