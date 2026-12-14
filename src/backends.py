from models.admins import Admins
from sqladmin.authentication import AuthenticationBackend
from sqlalchemy import select
from starlette.requests import Request

from src.config import settings
from src.database import session_admin_factory
from src.utils.crypto import CryptoService
from src.utils.logger import logger


class SQLAdminAuth(AuthenticationBackend):
    """Authentication backend for managing sqladmin sessions."""

    def __init__(self, secret_key: str) -> None:
        """Initialize crypto service and parent auth backend."""
        super().__init__(secret_key=secret_key)
        self.crypto = CryptoService()

    async def login(self, request: Request) -> bool:
        """Process administrator authentication request."""
        form = await request.form()
        email = form.get('username')
        password = form.get('password')

        if not email or not password:
            logger.warning('auth_attempt_missing_credentials')
            return False

        async with session_admin_factory() as session:
            stmt = select(Admins).where(Admins.email == email)
            result = await session.execute(stmt)
            admin_user = result.scalar_one_or_none()

            if not admin_user:
                logger.warning('auth_failed_user_not_found', email=email)
                return False

            is_valid = await self.crypto.verify_password(
                plain_password=str(password),
                hashed_password=admin_user.password_hash,
            )

            if is_valid:
                request.session.update(
                    {
                        'admin_id': str(admin_user.id),
                        'admin_role': admin_user.role.value,
                    }
                )
                logger.info(
                    'auth_successful',
                    email=email,
                    role=admin_user.role.value,
                )
                return True

            logger.warning('auth_failed_wrong_password', email=email)
            return False

    async def logout(self, request: Request) -> bool:
        """Clear administrator session on logout."""
        logger.info('auth_logout_initiated')
        request.session.clear()
        return True

    async def authenticate(self, request: Request) -> bool:
        """Verify if the current session is authenticated."""
        role = request.session.get('admin_role')
        if not role:
            return False
        return True


authentication_backend = SQLAdminAuth(secret_key=settings.ADMIN_SECRET_KEY)
