from sqlalchemy.orm import Session
from src.models.tag import Tag
from src.schemas.tag import TagCreate


def get_tags(db: Session):
    return db.query(Tag).all()


def get_tag_by_id(db: Session, tag_id: int):
    return db.get(Tag, tag_id)


def get_tag_by_name(db: Session, tag_name: str):
    return db.query(Tag).filter(Tag.name == tag_name).first()


def save_tag(db: Session, tag: TagCreate):
    db_tag = Tag(**tag.model_dump())
    db.add(db_tag)
    db.commit()
    db.refresh(db_tag)
    return db_tag


def update_tag(db: Session, tag_id: int, tag: TagCreate):
    db_tag = db.get(Tag, tag_id)
    db_tag.name = tag.name
    db.commit()
    db.refresh(db_tag)
    return db_tag


def delete_tag(db: Session, tag_id: int):
    """
    Elimina un tag por ID y retorna el objeto eliminado.
    Precondición: El tag con el ID proporcionado existe.
    """
    db_tag = db.get(Tag, tag_id)
    db.delete(db_tag)
    db.commit()
    return db_tag
