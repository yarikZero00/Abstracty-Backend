from fastapi import FastAPI

from app.handlers import import_handlers

app = FastAPI()

import_handlers(app=app)