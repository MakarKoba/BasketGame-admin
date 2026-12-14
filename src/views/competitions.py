from models.competitions import (
    Competition,
    CompetitionLevels,
    Document,
    Gender,
    ParticipationRequest,
    Staff,
    Team,
)
from sqladmin import ModelView
from wtforms import SelectField

from src.views.mixins import CompetitionsMixin


class CompetitionAdmin(CompetitionsMixin, ModelView, model=Competition):
    name = 'Турнир'
    name_plural = 'Турниры'

    column_labels = {
        'id': 'Идентификатор',
        'title': 'Полное название',
        'short_title': 'Короткое название',
        'gender': 'Пол',
        'age_group_id': 'Идентификатор возрастной группы',
        'level': 'Уровень',
        'start_at': 'Дата начала',
        'end_at': 'Дата окончания',
        'additional_information': 'Дополнительная информация',
        'teams_count': 'Количество команд',
        'organization_id': 'Идентификатор проводящей организации',
        'representative_id': 'Идентификатор представителя',
        'sport_hall_id': 'Идентификатор спортивного зала',
        'document_id': 'Идентификатор Положения о проведении',
        'status': 'Статус',
        'age_group': 'Возрастная группа',
        'organization': 'Проводящая организация',
        'representative': 'Представитель',
        'sport_hall': 'Спортивный зал',
        'creator': 'Создатель',
    }
    column_list = [
        'id',
        'short_title',
        'gender',
        'age_group',
        'teams_count',
        'status',
    ]
    column_details_list = [
        'id',
        'title',
        'short_title',
        'gender',
        'age_group_id',
        'age_group',
        'level',
        'start_at',
        'end_at',
        'additional_information',
        'teams_count',
        'organization_id',
        'organization',
        'representative_id',
        'representative',
        'sport_hall_id',
        'sport_hall',
        'document_id',
        'status',
        'creator',
    ]
    form_columns = [
        'title',
        'short_title',
        'gender',
        'age_group',
        'level',
        'start_at',
        'end_at',
        'additional_information',
        'teams_count',
        'organization',
        'representative',
        'sport_hall',
        'status',
        'creator',
    ]

    form_overrides = {
        Competition.level.key: SelectField,
        Competition.gender.key: SelectField,
    }
    form_args = {
        Competition.level.key: {
            'choices': [
                (CompetitionLevels.LOW.value, 'Начальный'),
                (CompetitionLevels.MIDDLE.value, 'Средний'),
                (CompetitionLevels.HIGH.value, 'Высокий'),
            ],
        },
        Competition.gender.key: {
            'choices': [
                (Gender.BOYS.value, 'Юноши'),
                (Gender.GIRLS.value, 'Девушки'),
                (Gender.MALE.value, 'Мужчины'),
                (Gender.FEMALE.value, 'Женщины'),
            ]
        },
    }


class DocumentAdmin(CompetitionsMixin, ModelView, model=Document):
    name = 'Положение'
    name_plural = 'Положения'

    column_labels = {
        'id': 'Идентификатор',
        'name': 'Название',
        'url': 'Ссылка на файл',
    }
    column_list = [
        'id',
        'name',
    ]
    column_details_list = {
        'id',
        'name',
        'url',
    }
    form_columns = [
        'name',
        'url',
    ]


class TeamAdmin(CompetitionsMixin, ModelView, model=Team):
    name = 'Команда'
    name_plural = 'Команды'

    column_labels = {
        'id': 'Идентификатор',
        'name': 'Название',
        'gender': 'Пол',
        'age_group_id': 'Идентификатор возрастной группы',
        'coach_id': 'Идентификатор тренера',
        'age_group': 'Возрастной группа',
        'coach': 'Тренер',
    }
    column_list = [
        'id',
        'name',
        'gender',
        'age_group',
    ]
    column_details_list = [
        'id',
        'name',
        'gender',
        'age_group_id',
        'age_group',
        'coach_id',
        'coach',
        'organization_id',
        'organization'
    ]
    form_columns = [
        'id',
        'name',
        'gender',
        'age_group',
        'coach',
        'organization',
    ]


class StaffAdmin(CompetitionsMixin, ModelView, model=Staff):
    name = 'Представитель'
    name_plural = 'Представители'

    column_labels = {
        'id': 'Идентификатор',
        'last_name': 'Фамилия',
        'first_name': 'Имя',
        'middle_name': 'Отчество',
        'phone': 'Номер телефона',
        'email': 'Электронная почта',
        'role': 'Роль',
    }
    column_list = [
        'id',
        'last_name',
        'first_name',
        'middle_name',
        'email',
        'role',
    ]
    column_details_list = [
        'id',
        'last_name',
        'first_name',
        'middle_name',
        'email',
        'phone',
        'role',
    ]
    form_columns = [
        'last_name',
        'first_name',
        'middle_name',
        'email',
        'phone',
        'role',
    ]


class ParticipationRequestAdmin(
    CompetitionsMixin, ModelView, model=ParticipationRequest
):
    name = 'Заявка на участие'
    name_plural = 'Заявки на участие'

    form_include_pk = False

    column_labels = {
        'competition_id': 'Идентификатор турнира',
        'team_id': 'Идентификатор команды',
        'request_status': 'Статус заявки',
        'competition': 'Турнир',
        'team': 'Команда',
    }
    column_list = [
        'competition',
        'team',
        'request_status',
    ]
    column_details_list = [
        'competition_id',
        'competition',
        'team_id',
        'team',
        'request_status',
    ]
    form_columns = [
        'competition',
        'team',
        'request_status',
    ]
