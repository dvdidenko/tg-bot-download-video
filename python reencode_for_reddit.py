import subprocess
from pathlib import Path
import re
from utils.name_utils import sanitize_filename

# === Папка с видео ===
input_folder = Path("Videos")  # Укажи свой путь
output_folder = input_folder / "reddit_ready"
output_folder.mkdir(exist_ok=True)

# === Поддерживаемые расширения ===
video_extensions = [".mp4", ".mov", ".mkv", ".webm", ".avi"]



# === Перекодировка одного видео ===
def reencode_video(input_path: Path, output_path: Path):
    cmd = [
        "ffmpeg",
        "-i", str(input_path),
        "-c:v", "libx264",
        "-preset", "fast",
        "-crf", "23",
        "-c:a", "aac",
        "-b:a", "128k",
        "-movflags", "+faststart",
        str(output_path)
    ]
    try:
        print(f"▶️ Перекодировка: {input_path.name} -> {output_path.name}")
        subprocess.run(cmd, check=True)
        print(f"✅ Готово: {output_path.name}\n")
    except subprocess.CalledProcessError as e:
        print(f"❌ Ошибка при перекодировке: {input_path.name}")
        print(f"   Код возврата: {e.returncode}\n")

# === Поиск и перекодировка всех видео ===
for video_file in input_folder.iterdir():
    if video_file.suffix.lower() in video_extensions and video_file.is_file():
        safe_name = sanitize_filename(video_file.stem)
        output_file = output_folder / (safe_name + "_reddit.mp4")

        # Проверка на существование выходного файла
        if output_file.exists():
            print(f"⏭️ Уже существует, пропуск: {output_file.name}")
            continue

        reencode_video(video_file, output_file)

print("🎉 Все подходящие видео обработаны.")
