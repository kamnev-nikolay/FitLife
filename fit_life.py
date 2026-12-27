# TODO: Нужные импорты
from re import fullmatch

# TODO: Спрашиваем у пользователя имя и сохраняем в переменную user_name
while True:
    user_name = input(
        "Добро пожаловать в FitLife! Давайте заполним анкету:\n"
        "Введите ваше имя (например Иван) -> "
    ).strip()
    if not fullmatch(r"[А-Яа-яЁё\s]+", user_name):
        print(
            "Ошибка, имя должно состоять из символов русского алфавита!",
            "Попробуйте ввести имя заново!",
            sep="\n",
        )
        continue
    break
print("Здравствуй", user_name, "продолжи заполнение анкеты!")

# TODO: Спрашиваем у пользователя возраст и сохраняем в переменную user_age
while True:
    age = input("Введите ваш возраст (например 27) -> ").strip()
    if not fullmatch(r"[0-9]+", age):
        print(
            "Ошибка, возраст должен быть целым числом и состоять из цифр!",
            "Попробуйте ввести возраст заново!",
            sep="\n",
        )
        continue
    user_age = int(age)
    break
print("Продолжи заполнение анкеты!")

# TODO: Спрашиваем у пользователя вес (в кг) и сохраняем в user_weight
while True:
    weight = input("Укажите ваш вес (в килограмах, например 90) -> ").strip()
    if not fullmatch(r"[0-9]+(?:\.[0-9]+)?", weight):
        print(
            "Ошибка, вес должен состоять из цифр!",
            "Попробуйте ввести вес заново!",
            sep="\n",
        )
        continue
    user_weight = float(weight)
    break
print("Продолжи заполнение анкеты!")

# TODO: Спрашиваем у пользователя рост (в метрах) и сохраняем в user_height
while True:
    height = input("Укажите ваш рост (в метрах, например 1.75) -> ").strip()
    if not fullmatch(r"[0-9]+(?:\.[0-9]+)?", height):
        print(
            "Ошибка, рост должен состоять из цифр!",
            "Попробуйте ввести рост заново!",
            sep="\n",
        )
        continue
    user_height = float(height)
    break
print(f"Здравствуй, {user_name}! Ваш отчет уже готов!")

# TODO: Рассчитываем индекс массы тела (округленный до 1 знака)
bmi = round(user_weight / (user_height**2), 1)

# TODO: Рассчитываем рекомендуемую норму воды
water_ml = user_weight * 30
water_l = round(water_ml / 1000, 2)

# TODO: Выводим готовый отчет пользователю: имя, возраст, имт и норму воды
circuit = "-" * 40
print(
    circuit,
    f"Имя: {user_name}",
    f"Возраст: {user_age}",
    f"Индекс Массы Тела: {bmi} (кг/м²)",
    f"Рекомендуемая норма воды: {water_l} (л)",
    circuit,
    "Расчет окончен. Будьте здоровы!",
    sep="\n",
)
