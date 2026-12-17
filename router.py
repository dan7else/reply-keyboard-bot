from aiogram import F, Router, types
from aiogram.filters import Command
from aiogram.types import ReplyKeyboardMarkup
from aiogram.utils.keyboard import ReplyKeyboardBuilder

router = Router()


def build_main_kb() -> ReplyKeyboardMarkup:
    builder = ReplyKeyboardBuilder()
    buttons = ["Помощь", "Привет", "Профиль", "О боте"]
    for text in buttons:
        builder.button(text=text)

    builder.adjust(2)
    return builder.as_markup(resize_keyboard=True)


@router.message(Command("start"))
async def cmd_start(message: types.Message):
    main_kb = build_main_kb()
    await message.answer("Привет! Меню:", reply_markup=main_kb)


@router.message(F.text == "Помощь")
async def button_help(message: types.Message):
    main_kb = build_main_kb()
    await message.answer(
        "Я бот помощник!\nНажимай на кнопки в меню для действия!",
        reply_markup=main_kb,
    )


@router.message(F.text == "Привет")
async def button_hello(message: types.Message):
    await message.answer("Привет! Чем помочь?")


@router.message(F.text == "Профиль")
async def button_prof(message: types.Message):
    user_id = message.from_user.id if message.from_user else "неизвестен"
    await message.answer(f"Статистика:\n\nID пользователя: {user_id}")

@router.message(F.text == "О боте")
async def button_settings(message: types.Message):
    main_kb = build_main_kb()
    await message.answer(
        "О боте:\nЯ учебный бот, созданный dan7else\nГИТХАБ: github.com/dan7else",
        reply_markup=main_kb,
    )
@router.message()
async def unknown(message: types.Message):
    main_kb = build_main_kb()
    await message.answer("Неизвестная команда.", reply_markup=main_kb)

