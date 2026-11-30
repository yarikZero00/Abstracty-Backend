from fastapi import FastAPI

from .forms import router as forms_router


def import_handlers(app: FastAPI):
    app.include_router(forms_router)