from unittest import result

from fastapi import APIRouter, Request, Query, HTTPException
from fastapi.templating import Jinja2Templates
from starlette import status
from starlette.responses import HTMLResponse

from schemas.animals import Animal, animal_list

router = APIRouter()
templates = Jinja2Templates(directory="templates")

@router.get("/")
async def animals(
        name: str = Query(None, desription="Название животного")):
    """Получить список животных"""
    result = animal_list
    if name is not None:
        result = [animal for animal in result if animal.name == name]

    return result

@router.get("/{animal_id}")
async def animal(animal_id:int):
    """Получить животное по id"""
    animal_id -=1

    if animal_id < 0 or animal_id >= len(animal_list):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail = "Animal not found")

    return animal_list[animal_id]


@router.post("/", response_model=Animal, status_code=status.HTTP_201_CREATED)
async def create_animal(animal: Animal):
    for a in animal_list:
        if a.name == animal.name:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail = "Animal already exists")

    animal_list.append(animal)

    return animal
