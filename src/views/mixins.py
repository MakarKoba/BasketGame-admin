from starlette.exceptions import HTTPException
from starlette.requests import Request
from starlette.responses import Response

from src.database import (
    engine_admin,
    engine_competition,
    session_admin_factory,
    session_competition_factory,
)


class BaseAdminMixin:
    # Атрибуты-словари, которые нужно объединять
    _merge_dicts = (
        'column_labels',
        'form_overrides',
        'form_args',
    )
    # Атрибуты-списки, которые нужно объединять без дублей
    _merge_lists = (
        'column_list',
        'column_details_list',
        'form_columns',
    )

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)

        # 1. Склеиваем словари
        for attr in cls._merge_dicts:
            merged = {}
            for base in reversed(cls.__mro__):
                if attr in base.__dict__ and base.__dict__[attr] is not None:
                    merged.update(base.__dict__[attr])
            if merged:
                setattr(cls, attr, merged)

        # 2. Склеиваем списки с сохранением порядка и без дубликатов
        for attr in cls._merge_lists:
            merged = []
            for base in reversed(cls.__mro__):
                if attr in base.__dict__ and base.__dict__[attr] is not None:
                    for item in base.__dict__[attr]:
                        if item not in merged:
                            merged.append(item)
            if merged:
                setattr(cls, attr, merged)

        # 3. Опционально: отправляем системные поля в конец списков
        tail_fields = ('created_at', 'updated_at')
        for attr in ('column_details_list',):
            current = getattr(cls, attr, None)
            if isinstance(current, list):
                head = [c for c in current if c not in tail_fields]
                tail = [c for c in tail_fields if c in current]
                setattr(cls, attr, head + tail)


class TimestampMixin(BaseAdminMixin):
    column_labels = {
        'created_at': 'Создано',
        'updated_at': 'Изменено',
    }
    column_details_list = [
        'created_at',
        'updated_at',
    ]


class RoleAccessMixin:
    """Mixin for strict role-based access control in sqladmin views."""

    can_create: bool
    can_edit: bool
    can_delete: bool
    read_only: bool = False

    def is_accessible(self, request: Request) -> bool:
        """Check if the user is authenticated globally."""
        return 'admin_role' in request.session

    @staticmethod
    def is_action_allowed(request: Request, name: str) -> bool:
        """Control granular view actions based on user role matrix."""
        role = request.session.get('admin_role')

        # 1. Regular: strict read-only access (no actions besides view)
        if role == 'regular':
            return name in ('list', 'details')

        # 2. Moderator: can do everything EXCEPT delete operations
        if role == 'moderator':
            if name == 'delete':
                return False
            return True

        # 3. Admin: full access
        if role == 'admin':
            return True

        return False

    async def list(self, request: Request) -> Response:
        """Override list view to dynamically grant action buttons."""
        role = request.session.get('admin_role')

        # Шаг 1: Запрещаем всё по умолчанию
        self.can_create = False
        self.can_edit = False
        self.can_delete = False

        # Шаг 2: Расширяем права по мере повышения уровня роли
        if not self.read_only:
            if role == 'moderator':
                self.can_create = True
                self.can_edit = True

            elif role == 'admin':
                self.can_create = True
                self.can_edit = True
                self.can_delete = True

        # noinspection PyUnresolvedReferences
        return await super().list(request)

    async def details(self, request: Request) -> Response:
        """Override details view to dynamically grant action buttons."""
        role = request.session.get('admin_role')

        # Запрещаем изменения по умолчанию
        self.can_edit = False
        self.can_delete = False

        # Явно выдаем разрешения
        if not self.read_only:
            if role == 'moderator':
                self.can_edit = True

            elif role == 'admin':
                self.can_edit = True
                self.can_delete = True

        # noinspection PyUnresolvedReferences
        return await super().details(request)

    # Жесткая серверная блокировка эндпоинтов на случай прямых URL-запросов
    async def create(self, request: Request) -> Response:
        """Guard persistence endpoint against unauthorized creation."""
        if not self.is_action_allowed(request, 'create'):
            raise HTTPException(status_code=403, detail='Forbidden')
        # noinspection PyUnresolvedReferences
        return await super().create(request)

    async def edit(self, request: Request) -> Response:
        """Guard persistence endpoint against unauthorized editing."""
        if not self.is_action_allowed(request, 'edit'):
            raise HTTPException(status_code=403, detail='Forbidden')
        # noinspection PyUnresolvedReferences
        return await super().edit(request)

    async def delete(self, request: Request) -> Response:
        """Guard persistence endpoint against unauthorized deletion."""
        if not self.is_action_allowed(request, 'delete'):
            raise HTTPException(status_code=403, detail='Forbidden')
        # noinspection PyUnresolvedReferences
        return await super().delete(request)


class AdminsMixin(RoleAccessMixin, TimestampMixin):
    engine = engine_admin

    def __init__(self):
        """Инициализация сессии базы администраторов."""
        super().__init__()
        self.session_maker = session_admin_factory

    def scaffold_session(self):
        """Возвращает чистую асинхронную сессию строго для базы админов."""
        return self.session_maker


class CompetitionsMixin(RoleAccessMixin, TimestampMixin):
    engine = engine_competition
    category = 'Соревнования'

    def __init__(self):
        """Инициализация сессии базы справочника стран."""
        super().__init__()
        self.session_maker = session_competition_factory

    def scaffold_session(self):
        """Возвращает чистую асинхронную сессию строго для базы стран."""
        return self.session_maker


class HandbookMixin(RoleAccessMixin, TimestampMixin):
    engine = engine_competition
    category = 'Справочник'

    def __init__(self):
        """Инициализация сессии базы справочника стран."""
        super().__init__()
        self.session_maker = session_competition_factory

    def scaffold_session(self):
        """Возвращает чистую асинхронную сессию строго для базы стран."""
        return self.session_maker


class UsersMixin(RoleAccessMixin, TimestampMixin):
    engine = engine_competition

    def __init__(self):
        """Инициализация сессии базы справочника стран."""
        super().__init__()
        self.session_maker = session_competition_factory

    def scaffold_session(self):
        """Возвращает чистую асинхронную сессию строго для базы стран."""
        return self.session_maker
