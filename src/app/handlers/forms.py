from fastapi import APIRouter

from ..models import ContactUsForm
from ..media.texts import ContactUs, ContactUsMessage
from bot.main import bot
from settings import settings

router = APIRouter(
    prefix="/form",
    tags=["Forms"]
)

@router.post("/contactus")
async def contact_us(form: ContactUsForm):
    text = ContactUsMessage if form.message else ContactUs
    
    for admin_id in settings.telegram_admins:
        await bot.send_message(
            chat_id=admin_id,
            text=text.format(
                service=form.service,
                name=form.name,
                phone=form.phone,
                email=form.email,
                message=form.message
            )
        )