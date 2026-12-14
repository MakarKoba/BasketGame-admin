from models.users import User
from sqladmin import ModelView

from src.views.mixins import UsersMixin


class UserAdmin(UsersMixin, ModelView, model=User):
    name = 'Пользователь'
    name_plural = 'Пользователи'

    column_labels = {
        'id': 'Идентификатор',
        'email': 'Электронная почта',
        'phone_number': 'Номер телефона',
        'last_name': 'Фамилия',
        'first_name': 'Имя',
        'second_name': 'Отчество',
        'hash_password': 'Пароль',
        'is_active': 'Активный',
        'is_terms_agreed': 'Дал согласие на обработку ПД',
        'is_blocked': 'Заблокирован',
        'is_onboarded': 'Прошел онбординг',
    }
    column_list = [
        'id',
        'email',
        'last_name',
        'first_name',
        'is_active',
        'is_blocked',
    ]
    column_details_list = [
        'id',
        'email',
        'phone_number',
        'last_name',
        'first_name',
        'second_name',
        'is_active',
        'is_terms_agreed',
        'is_blocked',
        'is_onboarded',
    ]
    form_columns = [
        'email',
        'phone_number',
        'last_name',
        'first_name',
        'second_name',
        'hash_password',
        'is_active',
        'is_terms_agreed',
        'is_blocked',
        'is_onboarded',
    ]
