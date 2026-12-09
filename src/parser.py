"""Синтаксический анализ конфигурационного языка."""

from pathlib import Path

from lark import Lark


GRAMMAR_PATH = Path(__file__).with_name("grammar.lark")

parser = Lark(
    GRAMMAR_PATH.read_text(encoding="utf-8"),
    parser="lalr",
)


def parse_config(text):
    """Выполняет синтаксический анализ входного текста."""
    return parser.parse(text)