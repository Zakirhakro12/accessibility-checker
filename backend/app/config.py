from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")
    database_url: str = "postgresql+psycopg://checker:checker@127.0.0.1:5433/checker"
    redis_url: str = "redis://127.0.0.1:6380"
    gemini_api_key: str = ""
    gemini_model: str = "gemini-3.8-flash"
    gemini_embedding_model: str = "gemini-embedding-2"
    explabs_api_key: str = ""
    explabs_model: str = "gpt-6-luna"
    


settings = Settings()