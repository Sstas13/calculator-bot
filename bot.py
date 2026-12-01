import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message

from calculator import Calculator
from database import init_db, get_from_cache, save_to_cache

BOT_TOKEN = "9022886859:AAFAu7Nf6p9HqOHrYvO5L9tAvSTSMAr_xBA"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()
calc = Calculator()
init_db()


@dp.message(F.text == "/start")
async def cmd_start(message: Message):
    await message.answer(
        "Привет! Я умный калькулятор с кэшем. 🧮\n"
        "Отправь мне пример в формате: `5+3` или `10/2` (пробелы не обязательны)",
        parse_mode="Markdown"
    )


@dp.message(F.text)
async def handle_calculation(message: Message):
    text = message.text.strip()
    
    # Удаляем все пробелы
    text = text.replace(" ", "")
    
    # Ищем операцию (начиная со второго символа, чтобы не путать с отрицательным числом)
    operation = None
    num1_str = None
    num2_str = None
    
    for i, char in enumerate(text[1:], start=1):
        if char in ("+", "-", "*", "/"):
            operation = char
            num1_str = text[:i]
            num2_str = text[i+1:]
            break
    
    # Если операцию не нашли
    if operation is None:
        await message.answer("Пробуй так: `5+3` или `5 + 3`", parse_mode="Markdown")
        return
    
    # Проверяем, что оба числа введены
    if not num1_str or not num2_str:
        await message.answer("Введи оба числа. Пробуй так: `5+3`", parse_mode="Markdown")
        return
    
    # Пытаемся превратить строки в числа
    try:
        num1 = float(num1_str)
        num2 = float(num2_str)
    except ValueError:
        await message.answer("Это не числа. Пробуй так: `5+3`", parse_mode="Markdown")
        return
    
    # Проверяем деление на ноль
    if operation == "/" and num2 == 0:
        await message.answer("На ноль делить нельзя! 🚫")
        return
    
    # Инициализируем флаг кэша
    from_cache = False
    
    # Создаём ключ для кэша (с нормализацией для + и *)
    if operation in ("+", "*"):
        key = (operation, min(num1, num2), max(num1, num2))
    else:
        key = (operation, num1, num2)

    # Ищем в базе данных
    cached_result = get_from_cache(operation, num1, num2)

    if cached_result is not None:
        calc.result = cached_result
        from_cache = True
    else:
        # Вычисляем
        match operation:
            case "+":
                calc.add(num1, num2)
            case "-":
                calc.subtract(num1, num2)
            case "*":
                calc.multiply(num1, num2)
            case "/":
                calc.divide(num1, num2)
        # Сохраняем в базу данных
        save_to_cache(operation, num1, num2, calc.result)
    
    # Отправляем ответ
    cache_status = "Да ✅" if from_cache else "Нет ❌"
    await message.answer(
        f"Результат: {calc.result}\n"
        f"Из кэша: {cache_status}"
    )


async def main():
    print("Бот запущен...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())