from fastapi import FastAPI

from src.app.handlers import import_handlers

app = FastAPI()

import_handlers(app=app)