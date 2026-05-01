from typing import MutableSequence, TypeVar
T= TypeVar("T")
from fastapi import APIRouter, Depends, HTTPException
from app.services.swap import hiService, sortService

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import text
from app.database import get_session, engine
from app.models.sqlMapping_fastapi import Person

router = APIRouter()

@router.get("/hi")
def hi(name: str = "World"):
    return hiService(name)

@router.get("/sort")
def sort(list: MutableSequence[T] = [5,4,3,6,0]):
    return sortService(list)

@router.get("/dbbyname1")
async def getdbv1(name: str, session: AsyncSession = Depends(get_session)):
    result = await session.get(Person, name)
    # returns an ORM object ::already rows:: direct return
    if not result:
        raise HTTPException(404, "Name not found")
    return result

@router.get("/dbbyname2")
async def getdbv2(name: str, session: AsyncSession = Depends(get_session)):
    result = await session.execute(text("SELECT * FROM contact_book.person WHERE name = :name"), {"name": name})
    row = result.mappings().first()
    # returns Result object(curser-like wrapper) NOT rows :: need to extract rows
    if not row:
        raise HTTPException(404, "Name not found")
    return dict(row)
