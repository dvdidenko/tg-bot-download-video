import unicodedata
import re

def sanitize_filename(text: str, replace_with: str = "_") -> str:
    print(text)
    # Удаление управляющих символов и форматных символов Unicode
    text = ''.join(c for c in text if unicodedata.category(c)[0] != "C")

    # Список запрещённых в Windows символов в имени файла
    forbidden_chars = r'[<>:"/\\|?*\x00-\x1F]'

    # Удаляем символы, опасные для путей и API
    text = re.sub(forbidden_chars, replace_with, text)

    # Удаляем спецсимволы, которые не являются буквами, цифрами, дефисом, пробелом или подчёркиванием
    text = re.sub(r'[^\w\s\-.,()\[\]ぁ-んァ-ン一-龯ーА-Яа-яЁё]', replace_with, text, flags=re.UNICODE)

    # Очищаем лишние подчёркивания/пробелы
    text = re.sub(r'[_\s]+', ' ', text).strip()
    print(text)
    return text
