from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    app_name: str = "PROJECT BLACK"
    app_version: str = "1.0.0"

    database_url: str = "sqlite:///./project_black.db"

    debug: bool = False
    api_key: str = ""

    model_config = SettingsConfigDict(
        env_file=".env"
    )


settings = Settings()