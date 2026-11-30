from logging import INFO, basicConfig, getLogger

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.app.handlers import import_handlers
from src.settings import settings

basicConfig(level=INFO)
logger = getLogger(__name__)

app = FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        settings.frontend_url,
        "http://localhost:5173",
    ],
    allow_methods=["*"],
    allow_headers=["*"],
)
import_handlers(app=app)