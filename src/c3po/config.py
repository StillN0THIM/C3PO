from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    ollama_host: str = "http://localhost:11434"
    ollama_model: str = "qwen2.5:7b-instruct-q4_K_M"
    postgres_url: str = "postgresql://c3po:c3po@localhost:5432/c3po"
    log_level: str = "INFO"

    class Config:
        env_file = ".env"

settings = Settings()