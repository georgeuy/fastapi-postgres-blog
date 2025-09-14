from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from src.api.deps import get_db
from src.services import tag as tag_service
from src.schemas import tag as tag_schema

router = APIRouter()


@router.get("/", response_model=List[tag_schema.Tag])
def read_tags(db: Session = Depends(get_db)):
    return tag_service.get_tags(db)


@router.get("/{tag_id}", response_model=tag_schema.Tag)
def read_tag_by_id(tag_id: int, db: Session = Depends(get_db)):
    db_tag = tag_service.get_tag_by_id(db, tag_id)
    if not db_tag:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Tag not found"
        )
    return db_tag


@router.get("/name/{tag_name}", response_model=tag_schema.Tag)
def read_tag_by_name(tag_name: str, db: Session = Depends(get_db)):
    db_tag = tag_service.get_tag_by_name(db, tag_name)
    if not db_tag:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Tag not found"
        )
    return db_tag


@router.post("/", response_model=tag_schema.Tag)
async def create_tag(tag: tag_schema.TagCreate, db: Session = Depends(get_db)):
    db_tag = tag_service.get_tag_by_name(db, tag.name)
    if db_tag:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Tag [{tag.name}] already registered",
        )
    return tag_service.save_tag(db, tag)


@router.put("/{tag_id}", response_model=tag_schema.Tag)
def update_tag(tag_id: int, tag: tag_schema.TagCreate, db: Session = Depends(get_db)):
    db_tag = tag_service.get_tag_by_id(db, tag_id)
    if not db_tag:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Tag not found"
        )
    return tag_service.update_tag(db, tag_id, tag)


@router.delete("/{tag_id}", response_model=tag_schema.Tag)
def delete_tag(tag_id: int, db: Session = Depends(get_db)):
    db_tag = tag_service.get_tag_by_id(db, tag_id)
    if not db_tag:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Tag not found"
        )
    return tag_service.delete_tag(db, tag_id)
