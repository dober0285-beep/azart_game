import asyncio
from aiogram import Bot, Dispatcher, Router, F
from aiogram.filters import Command, CommandStart
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton

# ───────────────────────────────────────
# Инициализация бота
# ───────────────────────────────────────

bot = Bot(token="7497303279:AAF_0EKuQJsyBM3oJ-VrNyYJSdlhhOj86_0")
dp = Dispatcher()
router = Router()

# ───────────────────────────────────────
# Глобальные переменные баланса
# ───────────────────────────────────────

users_bal = {}
BALANC = 10

# ───────────────────────────────────────
# Клавиатура меню
# ───────────────────────────────────────

main1 = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="кубики")],
        [KeyboardButton(text="дартс"), KeyboardButton(text="баскетболл")],
        [KeyboardButton(text="футбол"), KeyboardButton(text="казино")]
    ],
    resize_keyboard=True,
    input_field_placeholder="Выберите пункт меню"
)

# ───────────────────────────────────────
# Команда: /balanc
# ───────────────────────────────────────

@router.message(Command('balanc'))
async def balanc(message: Message):
    user_id = message.from_user.id
    if user_id not in users_bal:
        users_bal[user_id] = BALANC
    balanc_val = users_bal[user_id]
    await message.answer(f"Твой баланс: {balanc_val}")

# ───────────────────────────────────────
# Команда: /start
# ───────────────────────────────────────

@router.message(CommandStart())
async def handle_start(message: Message):
    user_id = message.from_user.id
    if user_id not in users_bal:
        users_bal[user_id] = BALANC
    balanc_val = users_bal[user_id]
    await message.answer(
        f"Привет, {message.from_user.full_name}! "
        f"Напиши команду /roll, и мы с тобой сыграем! "
        f"Твои деньги: {balanc_val}"
    )

# ───────────────────────────────────────
# Команда: /roll — выбор игры
# ───────────────────────────────────────

@router.message(Command("roll"))
async def roll(message: Message):
    await message.answer("Выбери игру!", reply_markup=main1)

# ───────────────────────────────────────
# Игра: кубики (🎲)
# ───────────────────────────────────────

@router.message(F.text == "кубики")
async def handle_roll(message: Message):
    user_id = message.from_user.id
    if users_bal.get(user_id, 0) < 1:
        await message.answer("Баланс слишком низкий")
        return
    users_bal[user_id] -= 1

    user_msg = await message.answer_dice(emoji="🎲")
    bot_msg = await message.answer_dice(emoji="🎲")

    user_value = user_msg.dice.value
    bot_value = bot_msg.dice.value

    await asyncio.sleep(3.5)

    result = f"У вас выпало: {user_value}\nУ бота выпало: {bot_value}"

    if user_value > bot_value:
        result += "\nВы победили!"
        users_bal[user_id] += 3
    elif user_value < bot_value:
        result += "\nБот победил!"
    else:
        result += "\nНичья!\nПереиграем? /roll"
        users_bal[user_id] += 1

    await message.answer(result)

# ───────────────────────────────────────
# Игра: дартс (🎯)
# ───────────────────────────────────────

@router.message(F.text == "дартс")
async def roll_dar(message: Message):
    user_id = message.from_user.id
    if users_bal.get(user_id, 0) < 1:
        await message.answer("Баланс слишком низкий")
        return
    users_bal[user_id] -= 1

    user_msg = await message.answer_dice(emoji="🎯")
    bot_msg = await message.answer_dice(emoji="🎯")

    user_value = user_msg.dice.value
    bot_value = bot_msg.dice.value

    await asyncio.sleep(3.5)

    result = f"У вас выпало: {user_value}\nУ бота выпало: {bot_value}"

    if user_value > bot_value:
        result += "\nВы победили!"
        users_bal[user_id] += 3
    elif user_value < bot_value:
        result += "\nБот победил!"
    else:
        result += "\nНичья!\nПереиграем? /roll"
        users_bal[user_id] += 1

    await message.answer(result)

# ───────────────────────────────────────
# Игра: баскетбол (🏀)
# ───────────────────────────────────────

@router.message(F.text == "баскетболл")
async def roll_basketball(message: Message):
    user_id = message.from_user.id
    if users_bal.get(user_id, 0) < 1:
        await message.answer("Баланс слишком низкий")
        return
    users_bal[user_id] -= 1

    user_msg = await message.answer_dice(emoji="🏀")
    bot_msg = await message.answer_dice(emoji="🏀")

    user_value = user_msg.dice.value
    bot_value = bot_msg.dice.value

    await asyncio.sleep(5)

    result = f"У вас выпало: {user_value}\nУ бота выпало: {bot_value}"

    if user_value > bot_value:
        result += "\nВы победили!"
        users_bal[user_id] += 3
    elif user_value < bot_value:
        result += "\nБот победил!"
    else:
        result += "\nНичья!\nПереиграем? /roll"
        users_bal[user_id] += 1

    await message.answer(result)

# ───────────────────────────────────────
# Игра: футбол (⚽)
# ───────────────────────────────────────

@router.message(F.text == "футбол")
async def roll_football(message: Message):
    user_id = message.from_user.id
    if users_bal.get(user_id, 0) < 1:
        await message.answer("Баланс слишком низкий")
        return
    users_bal[user_id] -= 1

    user_msg = await message.answer_dice(emoji="⚽")
    bot_msg = await message.answer_dice(emoji="⚽")

    user_value = user_msg.dice.value
    bot_value = bot_msg.dice.value

    await asyncio.sleep(5)

    result = f"У вас выпало: {user_value}\nУ бота выпало: {bot_value}"

    if user_value > bot_value:
        result += "\nВы победили!"
        users_bal[user_id] += 3
    elif user_value < bot_value:
        result += "\nБот победил!"
    else:
        result += "\nНичья!\nПереиграем? /roll"
        users_bal[user_id] += 1

    await message.answer(result)

# ───────────────────────────────────────
# Игра: казино (🎰)
# ───────────────────────────────────────

@router.message(F.text == "казино")
async def roll_casino(message: Message):
    user_id = message.from_user.id
    if users_bal.get(user_id, 0) < 1:
        await message.answer("Баланс слишком низкий")
        return
    users_bal[user_id] -= 1

    user_msg = await message.answer_dice(emoji="🎰")
    bot_msg = await message.answer_dice(emoji="🎰")

    user_value = user_msg.dice.value
    bot_value = bot_msg.dice.value

    await asyncio.sleep(5)

    result = f"У вас выпало: {user_value}\nУ бота выпало: {bot_value}"

    if user_value > bot_value:
        result += "\nВы победили!"
        users_bal[user_id] += 3
    elif user_value < bot_value:
        result += "\nБот победил!"
    else:
        result += "\nНичья!\nПереиграем? /roll"
        users_bal[user_id] += 1

    await message.answer(result)

# ───────────────────────────────────────
# Запуск бота
# ───────────────────────────────────────

async def main():
    dp.include_router(router)
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
        print("Бот запущен")
    except KeyboardInterrupt:
        print("Выход")