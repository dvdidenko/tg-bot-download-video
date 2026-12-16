videos_dir = "Videos"
yt_opts = {
    'ignoreerrors': True,
    'outtmpl': 'Videos/%(title)s.%(ext)s',
    'cookiefile': 'cookies.txt',
    'noconfirm': True,
    'keepvideo': False,
    'format': 'bestvideo+bestaudio/best/best',  # Приоритет MP4
    'merge_output_format': 'mp4',  # Формат после слияния потоков
    'noplaylist': True,
    'restrictfilenames': False,  # Отключаем авто-очистку, чтобы обработать вручную
    'windowsfilenames': True,
    'quiet': True
}

retries = 10

parameter_dont_download = "-i"