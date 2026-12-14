from contextlib import asynccontextmanager
from typing import AsyncGenerator

from fastapi import FastAPI
from sqladmin import Admin
from sqladmin.i18n import I18nConfig
from starlette.middleware.sessions import SessionMiddleware

from src.backends import authentication_backend
from src.config import settings
from src.database import engine_admin, session_admin_factory
from src.utils.logger import logger, setup_logger
from src.views import admins, competitions, handbook, users


@asynccontextmanager
async def lifespan(_app_instance: FastAPI) -> AsyncGenerator[None, None]:
    """Управление жизненным циклом приложения FastAPI."""
    setup_logger()
    logger.info('app_startup_initiated')

    yield

    logger.info('app_shutdown_initiated')


app = FastAPI(
    lifespan=lifespan,
    title='BasketGame-admin',
    description='Панель администратора сервиса BasketGame.',
    redirect_slashes=False,
)

app.add_middleware(
    SessionMiddleware,  # type: ignore[arg-type]
    secret_key=settings.ADMIN_SECRET_KEY,  # type: ignore[arg-type]
    max_age=settings.SESSION_LIFETIME,  # type: ignore[arg-type]
    https_only=False,  # type: ignore[arg-type]
    same_site='lax',  # type: ignore[arg-type]
)

admin = Admin(
    app=app,
    engine=engine_admin,
    session_maker=session_admin_factory,
    title='BasketGame',
    authentication_backend=authentication_backend,
    i18n_config=I18nConfig(
        default_locale='ru',
        language_switcher=['en', 'ru'],
    ),
)

app.state.admin = admin

admin.add_view(competitions.CompetitionAdmin)
admin.add_view(competitions.DocumentAdmin)
admin.add_view(competitions.TeamAdmin)
admin.add_view(competitions.StaffAdmin)
admin.add_view(competitions.ParticipationRequestAdmin)
admin.add_view(handbook.RegionAdmin)
admin.add_view(handbook.CityAdmin)
admin.add_view(handbook.OrganizationAdmin)
admin.add_view(handbook.SportHallAdmin)
admin.add_view(handbook.AgeGroupAdmin)
admin.add_view(users.UserAdmin)
admin.add_view(admins.AdminsAdmin)
