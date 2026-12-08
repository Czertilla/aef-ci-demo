"""Реестр персональных данных AEF на выпуске 0.5.1 (только метаданные полей, без значений)."""

FIELDS = [
    # ключ, название, аудитория по умолчанию, минимум, максимум, шифруется
    ("person.fullname", "ФИО", "context", "context", "all_users", False),
    ("profile.birthdate", "Дата рождения", "private", "private", "all_users", False),
    ("profile.workplace", "Место работы", "private", "private", "all_users", False),
    ("profile.diet", "Диета", "private", "private", "context", False),
    ("contact.email", "Электронная почта", "private", "private", "all_users", False),
    ("contact.phone", "Телефон", "private", "private", "all_users", False),
    ("contact.tg", "Telegram", "private", "private", "all_users", False),
    ("contact.vk", "ВКонтакте", "private", "private", "all_users", False),
    ("contact.address", "Адрес", "private", "private", "context", False),
    ("student.group", "Учебная группа", "context", "private", "all_users", False),
    ("student.student_id", "Номер студенческого билета", "private", "private", "private", False),
    ("student.study_terms", "Условия обучения", "private", "private", "private", False),
    ("passport.number", "Номер паспорта", "private", "private", "private", True),
    ("passport.issued_authority", "Кем выдан паспорт", "private", "private", "private", True),
    ("passport.issued_date", "Дата выдачи паспорта", "private", "private", "private", True),
    ("passport.expire_date", "Срок действия паспорта", "private", "private", "private", True),
    ("passport.birthplace", "Место рождения", "private", "private", "private", True),
    ("name_variant.fullname", "Вариант ФИО из паспорта", "private", "private", "private", False),
]

AUDIENCES = ("private", "context", "all_users")


def as_dicts():
    return [dict(key=k, label=l, default=d, min=lo, max=hi, encrypted=e) for k, l, d, lo, hi, e in FIELDS]


def validate():
    """Проверка реестра при старте, как validate_registry() в AEF."""
    rank = {a: i for i, a in enumerate(AUDIENCES)}
    keys = set()
    for f in as_dicts():
        assert f["key"] not in keys, f"повтор ключа {f['key']}"
        keys.add(f["key"])
        assert rank[f["min"]] <= rank[f["default"]] <= rank[f["max"]], f"умолчание вне границ: {f['key']}"
        assert not f["encrypted"] or f["max"] == "private", f"шифруемое поле шире private: {f['key']}"
