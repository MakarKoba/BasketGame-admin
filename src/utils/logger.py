import logging
import sys
from typing import List

import structlog
from structlog.types import Processor

from src.config import settings


def setup_logger() -> None:
    """Конфигурация процессоров structlog для веб-приложения."""

    # 1. Настраиваем корневой логгер стандартного логирования Python
    logging.basicConfig(
        format='%(message)s',
        stream=sys.stdout,
        level=logging.INFO,
    )

    structlog.stdlib.recreate_defaults()
    is_dev = settings.MODE == 'develop'

    processors: List[Processor] = [
        structlog.contextvars.merge_contextvars,
        structlog.stdlib.add_log_level,
        structlog.stdlib.add_logger_name,
        # Поможет понять, откуда пришел лог (например, от uvicorn)
        structlog.processors.TimeStamper(fmt='%Y-%m-%d %H:%M:%S', utc=True),
        structlog.processors.StackInfoRenderer(),
        structlog.processors.ExceptionRenderer(),
    ]

    if is_dev:
        processors.append(structlog.dev.ConsoleRenderer())
    else:
        processors.append(structlog.processors.dict_tracebacks)
        processors.append(structlog.processors.JSONRenderer())

    # 2. Настраиваем structlog на совместную работу со стандартной библиотекой
    structlog.configure(
        processors=processors,
        context_class=dict,
        logger_factory=structlog.stdlib.LoggerFactory(),
        wrapper_class=structlog.make_filtering_bound_logger(logging.INFO),
        cache_logger_on_first_use=True,
    )

    # 3. Перехватываем системные логи самого uvicorn и перенаправляем
    # их в обработчики structlog
    for logger_name in ('uvicorn', 'uvicorn.error'):
        logging_logger = logging.getLogger(logger_name)
        logging_logger.handlers = clear_handlers(logging_logger)
        logging_logger.propagate = True

    # 4. РЕШЕНИЕ: Фильтруем и глушим спам MAINT_NOTIFICATIONS от Redis
    redis_logger = logging.getLogger('redis.connection')

    class SuppressRedisMaintNotificationsFilter(logging.Filter):
        def filter(self, record: logging.LogRecord) -> bool:
            # Если строка лога содержит ошибку о подкоманде, отбрасываем её
            if 'MAINT_NOTIFICATIONS' in record.getMessage():
                return False
            return True

    redis_logger.addFilter(SuppressRedisMaintNotificationsFilter())


def clear_handlers(logger_instance: logging.Logger) -> list:
    """Удаляет существующие хендлеры, чтобы избежать дублирования в консоли."""
    for handler in logger_instance.handlers[:]:
        logger_instance.removeHandler(handler)
    return []


logger = structlog.get_logger()
