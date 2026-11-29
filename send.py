"""Send a plain-text Telegram message with credentials from the environment or .env."""

import argparse
import json
import os
import re
import sys
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


def read_dotenv(path):
    values = {}
    if not path.is_file():
        return values
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        line = line.strip().removeprefix("export ")
        if not line or line.startswith("#") or "=" not in line:
            continue
        name, value = line.split("=", 1)
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in ("'", '"'):
            value = value[1:-1]
        else:
            value = value.split(" #", 1)[0].rstrip()
        values[name.strip()] = value
    return values


def main():
    parser = argparse.ArgumentParser(description="Отправить сообщение в Telegram")
    parser.add_argument("text", help="Текст сводки")
    text = parser.parse_args().text
    if not text.strip() or len(text) > 4096:
        parser.error("текст должен содержать от 1 до 4096 символов")

    try:
        names = ("TELEGRAM_BOT_TOKEN", "TELEGRAM_CHAT_ID")
        env = {name: os.environ.get(name, "").strip() for name in names}
        if not all(env.values()):
            file_values = read_dotenv(Path(__file__).with_name(".env"))
            env = {name: value or file_values.get(name, "") for name, value in env.items()}
    except (OSError, UnicodeError):
        print("Не удалось прочитать .env.", file=sys.stderr)
        return 1

    token = env["TELEGRAM_BOT_TOKEN"]
    chat_id = env["TELEGRAM_CHAT_ID"]
    if not re.fullmatch(r"[0-9]+:[A-Za-z0-9_-]+", token) or not re.fullmatch(r"-?[0-9]+", chat_id):
        print("Укажите TELEGRAM_BOT_TOKEN и числовой TELEGRAM_CHAT_ID в окружении или .env.", file=sys.stderr)
        return 1

    request = Request(
        f"https://api.telegram.org/bot{token}/sendMessage",
        data=json.dumps({"chat_id": chat_id, "text": text}, ensure_ascii=False).encode("utf-8"),
        headers={"Content-Type": "application/json; charset=utf-8"},
        method="POST",
    )
    try:
        with urlopen(request, timeout=15) as response:
            result = json.load(response)
    except HTTPError as error:
        print(f"Telegram отклонил отправку (HTTP {error.code}).", file=sys.stderr)
        return 1
    except (URLError, TimeoutError, OSError, ValueError):
        print("Не удалось получить ответ от Telegram. Проверьте подключение.", file=sys.stderr)
        return 1

    if not isinstance(result, dict) or result.get("ok") is not True:
        print("Telegram не подтвердил отправку.", file=sys.stderr)
        return 1
    print("Отправлено.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
