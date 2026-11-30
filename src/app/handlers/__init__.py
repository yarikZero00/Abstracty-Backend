from fastapi import FastAPI

from src.app.handlers.forms import router as forms_router


def import_handlers(app: FastAPI):
    app.include_router(forms_router)