from fastapi import FastAPI
from src.core.config import settings
from src.api.routes import author, post, tag


app = FastAPI(title=settings.PROJECT_NAME, version=settings.PROJECT_VERSION)

app.include_router(tag.router, prefix="/tags", tags=["Etiquetas (tags)"])
app.include_router(author.router, prefix="/authors", tags=["Autores (authors)"])
