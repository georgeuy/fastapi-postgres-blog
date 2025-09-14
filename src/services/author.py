from typing import List, Optional
from fastapi import HTTPException
from sqlalchemy.orm import Session
from src.models.author import Author
from src.schemas.author import AuthorCreate


def get_authors(db: Session) -> List[Author]:
    return db.query(Author).all()


def get_author_by_id(db: Session, author_id: int) -> Optional[Author]:
    return db.get(Author, author_id)


def get_author_by_name(db: Session, name: str) -> List[Author]:
    return db.query(Author).filter(Author.name.ilike(f"%{name}%")).all()


def get_author_by_email(db: Session, email: str) -> Author:
    return db.query(Author).filter_by(email=email).first()


def create_author(db: Session, author: AuthorCreate) -> Author:
    # Verificar si ya existe un autor con el mismo email
    existing_author = get_author_by_email(db, email=author.email)
    if existing_author:
        raise HTTPException(
            status_code=400, detail="Ya existe un autor con este correo electrónico"
        )

    db_author = Author(**author.model_dump())
    db.add(db_author)
    db.commit()
    db.refresh(db_author)
    return db_author


def update_author(db: Session, author_id: int, author: AuthorCreate) -> Author:
    db_author = db.get(Author, author_id)
    if not db_author:
        raise HTTPException(status_code=404, detail="Autor no encontrado")

    modified = False

    if db_author.name != author.name:
        db_author.name = author.name
        modified = True

    if db_author.email != author.email:
        db_author.email = author.email
        modified = True

    if not modified:
        raise HTTPException(
            status_code=400, detail="No se enviaron datos para actualizar"
        )

    db.commit()
    db.refresh(db_author)

    return db_author


def delete_author(db: Session, author_id: int) -> Author:
    db_author = db.get(Author, author_id)
    if not db_author:
        raise HTTPException(status_code=404, detail="Autor no encontrado")

    db.delete(db_author)
    db.commit()
    return db_author
