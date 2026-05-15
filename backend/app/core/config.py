from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Partnership Intelligence Engine API"
    api_prefix: str = "/api/v1"
    database_url: str = "postgresql+psycopg2://pie_user:pie_pass@db:5432/pie_db"
    model_dir: str = "../ml/artifacts"
    cors_origins: list[str] = ["http://localhost:3000"]

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
