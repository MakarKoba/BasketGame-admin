from models.competitions import AgeGroup
from models.handbook import City, Organization, Region, SportHall
from sqladmin import ModelView

from src.views.mixins import HandbookMixin


class RegionAdmin(HandbookMixin, ModelView, model=Region):
    name = 'Регион'
    name_plural = 'Регионы'

    column_labels = {
        'id': 'Идентификатор',
        'name': 'Название',
    }
    column_list = [
        'id',
        'name',
    ]
    column_details_list = [
        'id',
        'name',
    ]
    form_columns = [
        'name',
    ]


class CityAdmin(HandbookMixin, ModelView, model=City):
    name = 'Город'
    name_plural = 'Города'

    column_labels = {
        'id': 'Идентификатор',
        'name': 'Название',
        'region_id': 'Идентификатор региона',
        'region': 'Регион',
    }
    column_list = [
        'id',
        'name',
        'region',
    ]
    column_details_list = [
        'id',
        'name',
        'region_id',
        'region',
    ]
    form_columns = [
        'name',
        'region',
    ]


class OrganizationAdmin(HandbookMixin, ModelView, model=Organization):
    name = 'Организация'
    name_plural = 'Организации'

    column_labels = {
        'id': 'Идентификатор',
        'short_name': 'Название',
        'full_name': 'Полное название',
        'address': 'Адрес',
        'city_id': 'Идентификатор города',
        'representative_id': 'Идентификатор представителя',
        'city': 'Город',
        'representative': 'Представитель',
        'creator': 'Создатель',
    }
    column_list = [
        'id',
        'short_name',
        'city',
    ]
    column_details_list = [
        'id',
        'short_name',
        'full_name',
        'address',
        'city_id',
        'city',
        'representative_id',
        'representative',
        'creator',
        'staff',
    ]
    form_columns = [
        'short_name',
        'full_name',
        'address',
        'city',
        'representative',
        'creator',
    ]


class SportHallAdmin(HandbookMixin, ModelView, model=SportHall):
    name = 'Спортзал'
    name_plural = 'Спортзалы'

    column_labels = {
        'id': 'Идентификатор',
        'name': 'Название',
        'address': 'Адрес',
        'city_id': 'Идентификатор города',
        'city': 'Город',
        'creator': 'Создатель',
    }
    column_list = [
        'id',
        'name',
        'city',
    ]
    column_details_list = [
        'id',
        'name',
        'address',
        'city_id',
        'city',
        'creator',
    ]
    form_columns = [
        'name',
        'address',
        'city',
        'creator',
    ]


class AgeGroupAdmin(HandbookMixin, ModelView, model=AgeGroup):
    name = 'Возрастная группа'
    name_plural = 'Возрастные группы'

    column_labels = {
        'id': 'Идентификатор',
        'birth_year': 'Год рождения',
    }
    column_list = [
        'id',
        'birth_year',
    ]
    column_details_list = [
        'id',
        'birth_year',
    ]
    form_columns = [
        'birth_year',
    ]
