
import json
import random

import telebot
from telebot.types import (
    BotCommand,
    ReplyKeyboardMarkup,
    KeyboardButton,
    WebAppInfo
)

from config import BOT_TOKEN

USERS_DATA_FILE = "users_data.json"

WEB_APP_URL = "https://USERNAME.github.io/REPOSITORY/"


def load_users_data():
    try:
        with open(USERS_DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return {}
    except json.JSONDecodeError:
        return {}


def save_users_data(users_data):
    with open(USERS_DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(users_data, file, ensure_ascii=False, indent=2)


users_data = load_users_data()

bot = telebot.TeleBot(BOT_TOKEN)

MOOD_REPLIES = {
    "втомився": "Привал — теж частина шляху. Відпочинь, а я постережу стежку.",
    "втомилась": "Привал — теж частина шляху. Відпочинь, а я постережу стежку.",
    "радію": "Ця радість личить мандрівнику. Нехай вона веде тебе до наступної вершини.",
    "боюся": "Страх означає, що попереду щось важливе. Дихай рівно — я йду поруч.",
    "боюсь": "Страх означає, що попереду щось важливе. Дихай рівно — я йду поруч.",
}

SECRET_WORD = "артефакт"

SECRET_REPLY = (
    "Ти знайшов прихований артефакт мандрівника. "
    "На камені вибито: «Той, хто бачить настрій іншого, вже не блукає наосліп»."
)

QUEST_TASKS = [
    "Знайди стежку, яку не показує жодна карта, і залиш на ній свій знак.",
    "Переправся через туманний брід, не розбудивши сторожа води.",
    "Розшифруй пісню нічного базару і дізнайся, де сховано ключ від воріт.",
    "Проведи подорожнього крізь ліс, де дерева міняються місцями.",
    "Піднімися на мовчазну вежу до світанку і запали там сигнал.",
]

INVENTORY_POOL = [
    "компас, що вказує на несказане",
    "ліхтар із світлом минулого дня",
    "мотузка, яка пам'ятає вузли",
    "мапа з берегами, яких ще немає",
    "фляга, повна дощу з іншої гори",
    "дзвіночок, що кличе дорогу назад",
]

RIDDLES = [
    "Іде з тобою весь день, але зникає, щойно сідає сонце. Хто це?",
    "Не має ніг, а долає гори. Не має голосу, а кличе далі. Що це?",
    "Що можна взяти в дорогу, але не покласти в наплічник?",
]

HELP_TEXT = (
    "Команди провідника:\n"
    "/start — почати розмову\n"
    "/app — відкрити провідника\n"
    "/quest — випадкова пригода\n"
    "/inventory або /bag — три артефакти з торби\n"
    "/riddle — загадка про мандри\n"
    "/dice — кинути кубик долі\n"
    "/help — список команд"
)

BOT_COMMANDS = [
    BotCommand("start", "Почати розмову"),
    BotCommand("app", "Відкрити провідника"),
    BotCommand("quest", "Випадкова пригода"),
    BotCommand("inventory", "Три артефакти з торби"),
    BotCommand("bag", "Короткий перегляд наплічника"),
    BotCommand("riddle", "Загадка провідника"),
    BotCommand("dice", "Кубик долі"),
    BotCommand("help", "Список команд"),
]

DEFAULT_REPLIES = [
    "{name}, стежка попереду тиха. Розкажи, куди кличе дорога.",
    "{name}, я слухаю. Навіть звичайне слово може стати картою.",
    "{name}, вітер несе твій голос. Продовжуй — я поруч.",
    "{name}, не кожен крок має бути подвигом. Іноді досить просто йти.",
]


def traveler_name(message):
    return message.from_user.first_name or "мандрівнику"


def get_or_create_user(users_data, message):
    user_id = str(message.from_user.id)

    if user_id not in users_data:
        users_data[user_id] = {
            "first_name": message.from_user.first_name or "Мандрівнику",
            "state": "idle",
            "completed_quests": 0,
            "current_quest": None,
            "inventory": []
        }

    record = users_data[user_id]

    record.setdefault(
        "first_name",
        message.from_user.first_name or "Мандрівнику"
    )
    record.setdefault("state", "idle")
    record.setdefault("completed_quests", 0)
    record.setdefault("current_quest", None)
    record.setdefault("inventory", [])

    return record


def app_keyboard():
    keyboard = ReplyKeyboardMarkup(resize_keyboard=True)

    keyboard.add(
        KeyboardButton(
            text="🧭 Відкрити провідника",
            web_app=WebAppInfo(url=WEB_APP_URL)
        )
    )

    return keyboard


@bot.message_handler(commands=["start"])
def send_welcome(message):
    name = traveler_name(message)

    record = get_or_create_user(users_data, message)

    completed_quests = record["completed_quests"]
    inventory_count = len(record["inventory"])

    save_users_data(users_data)

    if completed_quests > 0 or inventory_count > 0:
        text = (
            f"{name}, з поверненням, мандрівнику! 🌟\n\n"
            f"Твоя статистика:\n"
            f"🏆 Виконано квестів: {completed_quests}\n"
            f"🎒 Предметів у наплічнику: {inventory_count}\n\n"
            "Твоя пригода продовжується!"
        )
    else:
        text = (
            f"{name}, вітаю у світі пригод! 🧭\n\n"
            "Твоя подорож тільки починається. "
            "Виконуй завдання, збирай артефакти та досліджуй світ!"
        )

    bot.reply_to(
        message,
        text,
        reply_markup=app_keyboard()
    )


@bot.message_handler(commands=["app"])
def send_app(message):
    bot.send_message(
        message.chat.id,
        "Відкрий свій провідник та вирушай у пригоду! 🧭",
        reply_markup=app_keyboard()
    )


@bot.message_handler(commands=["quest"])
def send_quest(message):
    record = get_or_create_user(users_data, message)

    if record["state"] == "waiting_for_report":
        bot.reply_to(
            message,
            "Ти ще не завершив попереднє завдання! "
            "Спочатку надішли звіт про його виконання."
        )
        return

    quest = random.choice(QUEST_TASKS)

    record["current_quest"] = quest
    record["state"] = "waiting_for_report"

    save_users_data(users_data)

    bot.reply_to(
        message,
        f"⚔️ Твоє нове завдання:\n\n{quest}\n\n"
        "Коли виконаєш його, надішли звіт повідомленням у чат!"
    )


@bot.message_handler(commands=["inventory", "bag"])
def send_inventory(message):
    record = get_or_create_user(users_data, message)

    items = random.sample(INVENTORY_POOL, 3)

    record["inventory"] = items

    save_users_data(users_data)

    listing = "\n".join(
        f"• {item}" for item in items
    )

    bot.reply_to(
        message,
        f"🎒 У торбі мандрівника:\n\n{listing}"
    )


@bot.message_handler(content_types=["web_app_data"])
def handle_web_app_data(message):
    try:
        payload = json.loads(message.web_app_data.data)
    except (json.JSONDecodeError, AttributeError, TypeError):
        bot.reply_to(
            message,
            "Не вдалося прочитати дані. Спробуй ще раз."
        )
        return

    if not isinstance(payload, dict):
        bot.reply_to(message, "Отримано некоректні дані.")
        return

    if payload.get("type") == "inventory":
        record = get_or_create_user(users_data, message)

        items = payload.get("items", [])

        if not isinstance(items, list):
            items = []

        items = [
            item.strip()
            for item in items
            if isinstance(item, str) and item.strip()
        ]

        if items:
            record["inventory"] = items

            save_users_data(users_data)

            listing = "\n".join(
                f"• {item}" for item in items
            )

            bot.reply_to(
                message,
                f"🎒 Спорядження отримано!\n\n{listing}\n\n"
                "Тепер ти готовий до нової пригоди!"
            )
        else:
            bot.reply_to(
                message,
                "🎒 Твій наплічник поки що порожній!"
            )
    else:
        bot.reply_to(
            message,
            "Не вдалося розпізнати отримані дані."
        )


@bot.message_handler(commands=["riddle"])
def send_riddle(message):
    bot.reply_to(message, random.choice(RIDDLES))


@bot.message_handler(commands=["dice"])
def send_dice(message):
    roll = random.randint(1, 6)

    bot.reply_to(
        message,
        f"🎲 Кубик долі показав: {roll}! Твоя удача зростає"
    )


@bot.message_handler(commands=["help"])
def send_help(message):
    bot.reply_to(message, HELP_TEXT)


@bot.message_handler(func=lambda message: True, content_types=["text"])
def handle_message(message):
    record = get_or_create_user(users_data, message)

    text = message.text.lower().strip()

    if (
        record["state"] == "waiting_for_report"
        and record["current_quest"]
    ):
        completed_quest = record["current_quest"]

        record["completed_quests"] += 1
        record["current_quest"] = None
        record["state"] = "idle"

        save_users_data(users_data)

        bot.reply_to(
            message,
            f"✅ Звіт отримано! Квест виконано!\n\n"
            f"Твоє завдання: {completed_quest}\n\n"
            f"🏆 Усього виконано квестів: "
            f"{record['completed_quests']}\n\n"
            "Чудова робота, мандрівнику! "
            "Можеш вирушати до наступної пригоди через /quest."
        )
        return

    save_users_data(users_data)

    if SECRET_WORD in text:
        bot.reply_to(message, SECRET_REPLY)
        return

    for mood, reply in MOOD_REPLIES.items():
        if mood in text:
            bot.reply_to(message, reply)
            return

    name = traveler_name(message)

    bot.reply_to(
        message,
        random.choice(DEFAULT_REPLIES).format(name=name)
    )


if __name__ == "__main__":
    try:
        bot.set_my_commands(BOT_COMMANDS)
    except Exception as error:
        print(f"Не вдалося оновити меню команд: {error}")

    bot.infinity_polling()
