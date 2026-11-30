import asyncio
from logging import INFO, basicConfig, getLogger

from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import ErrorEvent, Message

from src.settings import settings

basicConfig(level=INFO)
logger = getLogger(__name__)

bot = Bot(token=settings.bot_token)

dp = Dispatcher()

@dp.errors()
async def global_error_handler(event: ErrorEvent):
    exception = event.exception
    update = event.update
    if update.message:
        await update.message.answer("Сталася помилка на стороні бота")
    logger.exception(
        "Unhandled exception",
        exc_info=exception
    )

@dp.message(CommandStart())
async def start(msg: Message):
    await msg.reply(f"Вітаємо в Abstracty Bot⚡\n Ваш ID: {msg.from_user.id}") #type: ignore

async def main():
    await dp.start_polling(bot)
    logger.info("Bot has been started.")

if __name__ == "__main__":
    asyncio.run(main())

