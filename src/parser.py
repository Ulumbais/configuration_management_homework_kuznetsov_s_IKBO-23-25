"""Синтаксический анализ конфигурационного языка."""

import json
from decimal import Decimal
from pathlib import Path

from lark import Lark, Transformer
from lark.exceptions import VisitError


GRAMMAR_PATH = Path(__file__).with_name("grammar.lark")

parser = Lark(
    GRAMMAR_PATH.read_text(encoding="utf-8"),
    parser="lalr",
)


class ConfigTransformer(Transformer):
    """Преобразует синтаксическое дерево в данные Python."""

    def __init__(self):
        """Создает хранилище констант."""
        super().__init__()
        self.constants = {}

    def number(self, items):
        """Преобразует число."""
        return Decimal(items[0])

    def string(self, items):
        """Преобразует строку."""
        return json.loads(items[0])

    def array(self, items):
        """Создает список."""
        return items

    def pair(self, items):
        """Создает пару из имени и значения."""
        name, value = items
        return str(name), value

    def dictionary(self, items):
        """Создает словарь."""
        return dict(items)

    def declaration(self, items):
        """Сохраняет значение константы."""
        name, value = items
        if name in self.constants:
            raise ValueError(f"Повторное объявление константы: {name}")
        self.constants[name] = value

    def constant(self, items):
        """Возвращает значение объявленной константы."""
        name = items[0]
        if name not in self.constants:
            raise ValueError(f"Неизвестная константа: {name}")
        return self.constants[name]

    def start(self, items):
        """Возвращает итоговое значение конфигурации."""
        return items[-1]


def parse_config(text):
    """Разбирает текст и возвращает данные Python."""
    tree = parser.parse(text)

    try:
        return ConfigTransformer().transform(tree)
    except VisitError as error:
        raise error.orig_exc from None
