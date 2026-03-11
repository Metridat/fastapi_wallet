from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    database_url: str = 'placeholder'

    model_config = {
        'env_file': '.env',
        'extra': 'ignore'
    }




settings = Settings()
