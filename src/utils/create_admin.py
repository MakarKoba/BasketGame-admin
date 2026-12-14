import asyncio
import getpass
import sys

from models.admins import AdminRole, Admins

from src.database import session_admin_factory
from src.utils.crypto import CryptoService
from src.utils.logger import logger, setup_logger


async def main() -> None:
    """Create a new super-administrator without interactive role selection."""
    setup_logger()
    crypto = CryptoService()

    print('=== Создание Супер-Администратора (Role: admin) ===')
    email = input('Email: ').strip()
    if not email:
        logger.error('cli_admin_creation_failed', reason='empty_email')
        print('Ошибка: Email не может быть пустым.')
        sys.exit(1)

    password = getpass.getpass('Пароль: ')
    password_confirm = getpass.getpass('Повторите пароль: ')

    if password != password_confirm:
        logger.error('cli_admin_creation_failed', reason='password_mismatch')
        print('Ошибка: Пароли не совпадают.')
        sys.exit(1)

    logger.info(
        'cli_admin_registration_initiated',
        email=email,
        role=AdminRole.ADMIN.value,
    )

    try:
        hashed_password = await crypto.hash_password(password)

        async with session_admin_factory() as session:
            new_admin = Admins(
                email=email,
                password_hash=hashed_password,
                role=AdminRole.ADMIN,
            )
            session.add(new_admin)
            await session.commit()

        logger.info(
            'cli_admin_creation_successful',
            email=email,
            role=AdminRole.ADMIN.value,
        )
        print(f'\nСупер-администратор {email} успешно создан!')

    except Exception as err:
        logger.exception('cli_admin_creation_system_fault', error=str(err))
        print(f'\nКритическая ошибка при сохранении: {err}')
        sys.exit(1)


if __name__ == '__main__':
    asyncio.run(main())
