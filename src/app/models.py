from enum import StrEnum

from pydantic import BaseModel, EmailStr

class Service(StrEnum):
    bot = "Telegram-бот"
    website = "Вебсайт"
    development = "Backend-розробка"

class ContactUsForm(BaseModel):
    name: str
    email: EmailStr
    phone: str
    service: Service
    message: str | None