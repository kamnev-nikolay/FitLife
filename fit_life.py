"""Приложение FitLife: помогает следить за здоровьем.

Собирает данные пользователя (имя, возраст, вес, рост),
рассчитывает индекс массы тела и рекомендуемую норму воды.
"""

from re import fullmatch

import constants as c

while True:

    user_name = (
        input(
            "Добро пожаловать в FitLife! Давайте заполним анкету:\n"
            "Введите ваше имя (например Иван) -> "
        )
        .strip()
        .title()
    )

    if not fullmatch(r"[А-Яа-яЁё\s]+", user_name):
        print(
            "Ошибка, имя должно состоять из символов русского алфавита!",
            "Попробуйте ввести имя заново!",
            sep="\n",
        )
        continue
    break
print(f"Здравствуй, {user_name}! Продолжи заполнение анкеты.")

while True:

    age = input("Сколько вам полных лет? -> ").strip()
    if not fullmatch(r"[1-9][0-9]*", age):
        print(
            "Ошибка, возраст должен быть"
            "целым числом больше нуля (например 27)!",
            "Попробуйте ввести возраст заново!",
            sep="\n",
        )
        continue
    user_age = int(age)
    break
print("Продолжи заполнение анкеты!")

while True:

    weight = input("Укажите ваш вес в кг (например 90 или 90.5) -> ").strip()
    if not fullmatch(r"(?:0|[1-9][0-9]*)(?:\.[0-9]+)?", weight):
        print(
            "Ошибка, вес должен быть числом"
            "в килограммах (например 90 или 90.5)!",
            "Попробуйте ввести вес заново!",
            sep="\n",
        )
        continue
    user_weight = float(weight)
    if user_weight <= 0:
        print(
            "Ошибка, вес должен быть больше нуля!",
            "Попробуйте ввести вес заново!",
            sep="\n",
        )
        continue
    break
print("Продолжи заполнение анкеты!")

while True:
    height = input("Укажите ваш рост в метрах (например 1.75) -> ").strip()
    if not fullmatch(r"(?:0|[1-9][0-9]*)(?:\.[0-9]+)?", height):
        print(
            "Ошибка, рост должен быть числом в метрах (например 1.75)!",
            "Попробуйте ввести рост заново!",
            sep="\n",
        )
        continue
    user_height = float(height)
    if user_height <= 0:
        print(
            "Ошибка, рост должен быть больше нуля!",
            "Попробуйте ввести рост заново!",
            sep="\n",
        )
        continue
    break
print(f"Здравствуй, {user_name}! Ваш отчет уже готов!")

# ИМТ по формуле ВОЗ: вес (кг) / рост (м)², округляем до 1 знака
bmi = round(user_weight / (user_height**2), 1)

# Норма воды: 30 мл на кг веса (константа в constants), мл → л
water_ml = user_weight * c.WATER_INTAKE_NORM_KG
water_l = round(water_ml / 1000, 2)

# Выводим готовый отчет пользователю: имя, возраст, имт и норму воды
separator = c.MAX_OVERFLOW * c.TOTAL
print(
    separator,
    f"Имя: {user_name}",
    f"Возраст: {user_age}",
    f"Индекс Массы Тела: {bmi} (кг/м²)",
    f"Рекомендуемая норма воды: {water_l} (л)",
    separator,
    "Расчет окончен. Будьте здоровы!",
    sep="\n",
)
