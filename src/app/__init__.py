from fastapi import FastAPI
from logging import getLogger, basicConfig, INFO

from src.app.handlers import import_handlers
from src.settings import settings

basicConfig(level=INFO)
logger = getLogger(__name__)

app = FastAPI()

import_handlers(app=app)
logger.info(f"bot token: {settings.bot_token}")