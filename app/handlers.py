import asyncio
import os
import re

from aiogram import F, Router
from aiogram.types import Message
from aiogram.types.input_file import FSInputFile
from aiogram.exceptions import TelegramAPIError
from downloader import yt_dlp_download
from cfg import videos_dir, retries, parameter_dont_download


router = Router()


@router.message(F.text.contains('http'))
async def process_find_reg(message: Message):
    if parameter_dont_download not in message.text:
        # await message.answer(message.text)
        links = re.findall(r'https?://\S+', message.text)  # вернёт список ссылок
        filenames = []
        try:
            result = yt_dlp_download(links, filenames)
            if result == 1:
                await message.reply("Я не могу отправить файл больше 50МБ.")
        except Exception as e:
            if '\'NoneType\' object is not subscriptable' in str(e):
                await message.reply(
                                    'Похоже, что-то пошло не так. Обратитесь к @Colorblind77 за помощью.'
                                    )

            else:
                await message.reply(str(e))


        for f in filenames:
            video_path = os.path.join(videos_dir, f)
            print(video_path)
            video = FSInputFile(str(video_path))



            #await message.reply("Отправляю Видео")
            for i in range(retries):
                try:
                    await message.reply_video(video)
                    break
                except TelegramAPIError as e:
                    if "Request Entity Too Large" in str(e):
                        await message.reply("Я не могу отправить файл больше 50МБ.")
                        break
                    elif i < retries-1:
                        await asyncio.sleep(2 ** i)
                    else:
                        await message.reply(str(e))

            await asyncio.sleep(5)
            if "!save" not in message.text:
                os.remove(video_path)
