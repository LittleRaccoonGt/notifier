from pydantic_settings import BaseSettings


class Settings(BaseSettings):

    bot_token: str
    chat_id: int

    host: str = "0.0.0.0"
    port: int = 8080


settings = Settings()
