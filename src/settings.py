from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8"
    )
    bot_token: str = Field()
    telegram_admins: list[int] = Field()
    frontend_url: str = Field()
    bot_webhook_url: str = Field()
    webhook_secret: str = Field()

settings = Settings() # type: ignore