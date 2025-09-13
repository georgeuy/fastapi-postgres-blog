from sqlalchemy import Column, BigInteger, String
from src.database.base_class import Base


class Author(Base):
    __tablename__ = "authors"

    id = Column(BigInteger, primary_key=True, index=True)
    name = Column(String)
    email = Column(String, unique=True, index=True)
