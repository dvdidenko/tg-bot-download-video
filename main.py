import asyncio
import app
from aiogram import Bot, Dispatcher, F
import aiogram.exceptions
from aiogram.loggers import dispatcher
from aiogram.types import Message
from aiogram.filters import CommandStart, Command

from app.handlers import router


async def main():
    bot = Bot(token='7770255580:AAG0gH6n1aoXEXL1k9P4h4Iciec5bwtfnmM')
    dp = Dispatcher()
    dp.include_router(router)
    await dp.start_polling(bot)

if __name__ == '__main__':
    try:
        asyncio.run(main())
    except aiogram.exceptions.TelegramNetworkError:
        print('Бот выключен вручную')
    except KeyboardInterrupt:
        print('Бот выключен вручную')
