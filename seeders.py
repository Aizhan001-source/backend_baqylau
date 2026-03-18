import asyncio
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from uuid import uuid4

from data_access.db.session import AsyncSessionLocal
from data_access.db.models.warehouse import Warehouse
from data_access.db.models.item import Item


async def seed_warehouses(db: AsyncSession):
    warehouses_data = [
        {"name": "Aizhan_Almaty", "location": "Almaty", "capacity": "1000"},
        {"name": "Aizhan_Astana", "location": "Astana", "capacity": "500"},
    ]

    for w in warehouses_data:
        result = await db.execute(
            select(Warehouse).where(Warehouse.name == w["name"])
        )
        exists = result.scalar_one_or_none()

        if not exists:
            db.add(
                Warehouse(
                    id=uuid4(),
                    name=w["name"],
                    location=w["location"],
                    capacity=w["capacity"]
                )
            )

    await db.commit()


async def seed_items(db: AsyncSession):
    result = await db.execute(select(Warehouse))
    warehouses = result.scalars().all()

    items_data = [
        {"title": "Laptop", "quantity": 50, "warehouse_name": "Aizhan_Almaty"},
        {"title": "Mouse", "quantity": 150, "warehouse_name": "Aizhan_Almaty"},
        {"title": "Keyboard", "quantity": 70, "warehouse_name": "Aizhan_Astana"},
    ]

    for i in items_data:
        result = await db.execute(
            select(Item).where(Item.title == i["title"])
        )
        exists = result.scalar_one_or_none()

        if not exists:
            warehouse = next(
                (w for w in warehouses if w.name == i["warehouse_name"]),
                None
            )

            if warehouse:
                db.add(
                    Item(
                        id=uuid4(),
                        title=i["title"],
                        quantity=i["quantity"],
                        warehouse_id=warehouse.id
                    )
                )

    await db.commit()