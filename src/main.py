from fastapi import FastAPI

from src.core.config import settings
from src.database.base_class import Base

app = FastAPI(title=settings.PROJECT_NAME, version=settings.PROJECT_VERSION)
