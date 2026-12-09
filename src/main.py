"""Интерфейс командной строки."""

import argparse
import sys
from pathlib import Path

from lark.exceptions import LarkError

from src.parser import parse_config
from src.converter import to_xml


def main():
    """Читает конфигурацию и выводит XML."""
    parser = argparse.ArgumentParser(
        description="Транслятор конфигурационного языка в XML"
    )
    parser.add_argument(
        "--input",
        required=True,
        help="Путь к файлу конфигурации",
    )
    args = parser.parse_args()

    try:
        text = Path(args.input).read_text(encoding="utf-8")
        data = parse_config(text)
        print(to_xml(data))
    except (OSError, ValueError, LarkError) as error:
        print(f"Ошибка: {error}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
