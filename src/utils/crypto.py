from argon2 import PasswordHasher
from argon2.exceptions import (
    InvalidHashError,
    VerificationError,
    VerifyMismatchError,
)
from fastapi.concurrency import run_in_threadpool

from src.utils.logger import logger

_ph = PasswordHasher()


class CryptoService:
    """Service for non-blocking password hashing and verification."""

    async def hash_password(self, password: str) -> str:
        """Generate a password hash without blocking the event loop."""
        logger.info('password_hashing_started')
        try:
            hashed: str = await run_in_threadpool(_ph.hash, password)
            logger.info('password_hashing_successful')
            return hashed
        except Exception as err:
            logger.error('password_hashing_failed', error=str(err))
            raise

    async def verify_password(
        self, plain_password: str, hashed_password: str
    ) -> bool:
        """Verify password against a hash in an independent thread pool."""
        preview: str = hashed_password[:10] + '...'
        logger.info(
            'password_verification_started',
            hashed_password_preview=preview,
        )

        try:
            await run_in_threadpool(
                _ph.verify, hashed_password, plain_password
            )
            logger.info('password_verification_successful', match=True)
            return True
        except VerifyMismatchError:
            logger.warning(
                'password_verification_failed',
                match=False,
                reason='mismatch',
            )
            return False
        except (VerificationError, InvalidHashError) as err:
            logger.error(
                'password_verification_error',
                reason='invalid_hash_format',
                error=str(err),
            )
            return False
        except Exception as err:
            logger.exception(
                'password_verification_system_fault', error=str(err)
            )
            return False
