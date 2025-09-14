from sqlalchemy import BigInteger, Column, ForeignKey, Table
from src.database.base_class import Base


post_tag = Table(
    "posts_tags",
    Base.metadata,
    Column("post_id", BigInteger, ForeignKey("posts.id"), primary_key=True),
    Column("tag_id", BigInteger, ForeignKey("tags.id"), primary_key=True),
)
