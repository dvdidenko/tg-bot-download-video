from yt_dlp import YoutubeDL
from cfg import yt_opts, videos_dir
from utils.name_utils import sanitize_filename
import subprocess
import os

def yt_dlp_download(links: list, filenames: list):

    # Скачать все видео что есть в сообщении
    #{
    with YoutubeDL(yt_opts) as ydl:
        for link in links:

            # await message.reply('Собираю инфу видео')y
            info = ydl.extract_info(link, download=False)
            print(info)
            file_name = f"{sanitize_filename(info['title'])}.{info['ext']}"

            download_opts = {
                **yt_opts,
                'outtmpl': f'{videos_dir}/{file_name}',
            }

            filenames.append(file_name)
            with YoutubeDL(download_opts) as ydl_download:
                ydl_download.download(link)
        #}

        # Изменения кодека чтобы айфон мог воспроизводить видео
        #{
        command = [
            "ffmpeg",
            "-i", f'{videos_dir}/{file_name}',
            "-c:v", "libx264",
            "-profile:v", "baseline",
            "-level", "3.0",
            "-pix_fmt", "yuv420p",
            "-c:a", "aac",
            "-movflags", "+faststart",
            f'{videos_dir}/redacted_{file_name}'
        ]



        subprocess.run(command, check=True)
        # }

        os.remove(f'{videos_dir}/{file_name}')
        os.rename( f'{videos_dir}/redacted_{file_name}', f'{videos_dir}/{file_name}')

        return 0

