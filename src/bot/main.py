from logging import INFO, basicConfig, getLogger

from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import ErrorEvent, Message
from aiogram.webhook.aiohttp_server import SimpleRequestHandler, setup_application
from aiohttp import web

from src.settings import settings

basicConfig(level=INFO)
logger = getLogger(__name__)

WEBHOOK_PATH = "/webhook"
WEB_SERVER_HOST = "0.0.0.0"
WEB_SERVER_PORT = 8000

bot = Bot(token=settings.bot_token)

dp = Dispatcher()


@dp.errors()
async def global_error_handler(event: ErrorEvent):
    exception = event.exception
    update = event.update
    if update.message:
        await update.message.answer("Сталася помилка на стороні бота")
    logger.exception("Unhandled exception", exc_info=exception)


@dp.message(CommandStart())
async def start(msg: Message):
    await msg.reply(f"Вітаємо в Abstracty Bot⚡\nВаш ID: {msg.from_user.id}")  # type: ignore


async def on_startup(bot: Bot):
    await bot.set_webhook(
        url=f"{settings.bot_webhook_url}{WEBHOOK_PATH}",
        secret_token=settings.webhook_secret,
        allowed_updates=dp.resolve_used_update_types(),
        drop_pending_updates=True,
    )
    logger.info("Webhook set: %s%s", settings.bot_webhook_url, WEBHOOK_PATH)


async def on_shutdown(bot: Bot):
    await bot.session.close()


async def healthcheck(request: web.Request) -> web.Response:
    return web.Response(text="ok")


def main():
    dp.startup.register(on_startup)
    dp.shutdown.register(on_shutdown)

    app = web.Application()
    app.router.add_get("/", healthcheck)

    SimpleRequestHandler(
        dispatcher=dp,
        bot=bot,
        secret_token=settings.webhook_secret,
    ).register(app, path=WEBHOOK_PATH)
    setup_application(app, dp, bot=bot)

    web.run_app(app, host=WEB_SERVER_HOST, port=WEB_SERVER_PORT)


if __name__ == "__main__":
    main()