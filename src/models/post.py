from sqlalchemy import (
    Boolean,
    Column,
    BigInteger,
    String,
    DateTime,
    Text,
    func,
    ForeignKey,
    Table,
)
from sqlalchemy.orm import relationship
from src.database.base_class import Base
from src.models.associations import post_tag


class Post(Base):
    __tablename__ = "posts"

    id = Column(BigInteger, primary_key=True, index=True)
    title = Column(String, index=True)
    content = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    published_at = Column(
        DateTime(timezone=True), server_default=func.now(), nullable=True
    )
    published = Column(Boolean, default=False)
    author_id = Column(BigInteger, ForeignKey("authors.id"))

    # relations
    author = relationship("Author", back_populates="posts")
    tags = relationship("Tag", secondary=post_tag, back_populates="posts")
