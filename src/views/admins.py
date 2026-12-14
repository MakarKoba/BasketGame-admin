from typing import Any

from models.admins import Admins
from sqladmin import ModelView
from starlette.requests import Request

from src.utils.crypto import CryptoService
from src.views.mixins import AdminsMixin


class AdminsAdmin(AdminsMixin, ModelView, model=Admins):
    crypto = CryptoService()
    name = 'Администратор'
    name_plural = 'Администраторы'

    column_labels = {
        'id': 'Идентификатор',
        'role': 'Уровень доступа',
        'email': 'Электронная почта',
        'password_hash': 'Пароль'
    }
    column_list = [
        'id',
        'email',
        'password_hash',
        'role',
    ]
    column_details_list = [
        'id',
        'email',
        'role',
    ]
    form_columns = [
        'email',
        'password_hash',
        'role',
    ]
    form_args = {
        'password_hash': {
            'label': 'Пароль',
            'render_kw': {'type': 'password'},
        }
    }

    async def on_model_change(
        self, data: dict, model: Any, is_created: bool, request: Request
    ) -> None:
        """Hash the plain password string before database persistence."""
        # Перехватываем введенный текст и превращаем его в хэш Argon2
        if 'password_hash' in data and data['password_hash']:
            plain_password = str(data['password_hash'])
            hashed = await self.crypto.hash_password(plain_password)
            data['password_hash'] = hashed

    def is_accessible(self, request: Request) -> bool:
        """Only users with admin role can access this specific view."""
        return request.session.get('admin_role') == 'admin'

    def is_visible(self, request: Request) -> bool:
        """Hide the admin entity tab from the sidebar for non-admins."""
        return request.session.get('admin_role') == 'admin'
