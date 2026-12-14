from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class CoreSettings(BaseSettings):
    """Базовый класс конфигурации проекта."""

    ENV_FILE_PATH: Path = Path.cwd() / '.env'
    model_config = SettingsConfigDict(
        env_file=ENV_FILE_PATH,
        env_file_encoding='utf8',
        extra='ignore',
    )


class AdminDBSettings(CoreSettings):
    """Настройки конфигурации базы данных."""

    model_config = CoreSettings.model_config.copy()
    model_config['env_prefix'] = 'ADMIN_'

    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    POSTGRES_DB: str
    POSTGRES_PORT: int
    POSTGRES_HOST: str

    @property
    def db_url(self) -> str:
        """URL для подключения к базе данных."""
        return (
            f'postgresql+asyncpg://'
            f'{self.POSTGRES_USER}:'
            f'{self.POSTGRES_PASSWORD}@'
            f'{self.POSTGRES_HOST}:'
            f'{self.POSTGRES_PORT}/'
            f'{self.POSTGRES_DB}'
        )


class CompetitionDBSettings(CoreSettings):
    """Настройки конфигурации базы данных."""

    model_config = CoreSettings.model_config.copy()
    model_config['env_prefix'] = 'COMPETITION_'

    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    POSTGRES_DB: str
    POSTGRES_PORT: int
    POSTGRES_HOST: str

    @property
    def db_url(self) -> str:
        """URL для подключения к базе данных."""
        return (
            f'postgresql+asyncpg://'
            f'{self.POSTGRES_USER}:'
            f'{self.POSTGRES_PASSWORD}@'
            f'{self.POSTGRES_HOST}:'
            f'{self.POSTGRES_PORT}/'
            f'{self.POSTGRES_DB}'
        )


class Settings(CoreSettings):
    """Общие настройки конфигурации проекта."""

    db_admin: AdminDBSettings = AdminDBSettings()
    db_competition: CompetitionDBSettings = CompetitionDBSettings()

    MODE: str
    ADMIN_SECRET_KEY: str = 'LOCAL_DEVELOPMENT_ADMIN_SECRET_SECRET_SECRET_123'
    SESSION_LIFETIME: int = 3600 * 12


settings = Settings()
