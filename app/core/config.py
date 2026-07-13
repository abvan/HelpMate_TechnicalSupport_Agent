from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "HelpMate Technical Support API"
    app_version: str = "0.1.0"
    debug: bool = False
    api_prefix: str = "/api"
    secret_key: str = "change-me-in-production"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
