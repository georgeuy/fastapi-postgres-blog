from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from src.schemas import author as author_schema
from src.api.deps import get_db
from src.services import author as author_service

router = APIRouter()


@router.get("/", response_model=List[author_schema.Author])
async def get_authors(db: Session = Depends(get_db)):
    authors = author_service.get_authors(db)
    if not authors:
        raise HTTPException(
            status_code=404, detail="There's not authors registered yet"
        )
    return authors


@router.get("/{author_id}", response_model=author_schema.Author)
def get_author_by_id(author_id: int, db: Session = Depends(get_db)):
    author = author_service.get_author_by_id(db, author_id)
    if not author:
        raise HTTPException(status_code=404, detail=f"author [{author_id}] not found")
    return author


@router.post(
    "/", response_model=author_schema.Author, status_code=status.HTTP_201_CREATED
)
def create_author(author: author_schema.AuthorCreate, db: Session = Depends(get_db)):
    new_author = author_service.create_author(db, author)
    return new_author


@router.get("/search/name/{name}", response_model=List[author_schema.Author])
def search_author_by_name(name: str, db: Session = Depends(get_db)):
    authors = author_service.get_author_by_name(db, name=name)
    if not authors:
        raise HTTPException(
            status_code=404, detail="No se encontraron autores con ese nombre"
        )
    return authors


@router.get("/search/email/{email}", response_model=author_schema.Author)
def search_author_by_email(email: str, db: Session = Depends(get_db)):
    db_author = author_service.get_author_by_email(db, email=email)
    if db_author is None:
        raise HTTPException(
            status_code=404, detail="No se encontró autor con ese email"
        )
    return db_author


@router.put("/{author_id}", response_model=author_schema.Author)
async def update_author(
    author_id: int, author: author_schema.AuthorCreate, db: Session = Depends(get_db)
):
    return author_service.update_author(db=db, author_id=author_id, author=author)


@router.delete("/{author_id}", response_model=author_schema.Author)
def delete_author(author_id: int, db: Session = Depends(get_db)):
    return author_service.delete_author(db=db, author_id=author_id)
