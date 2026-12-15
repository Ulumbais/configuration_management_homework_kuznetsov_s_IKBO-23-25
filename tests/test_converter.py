
"""Тестирование преобразования данных в XML."""

import unittest
import xml.etree.ElementTree as et
from decimal import Decimal

from src.converter import to_xml


class TestConverter(unittest.TestCase):
    """Проверяет формирование XML."""

    def test_number(self):
        """Проверяет преобразование числа."""
        root = et.fromstring(to_xml(Decimal("42")))
        self.assertEqual(root.text, "42")

    def test_string(self):
        """Проверяет преобразование строки."""
        root = et.fromstring(to_xml("Hello"))
        self.assertEqual(root.text, "Hello")

    def test_array(self):
        """Проверяет преобразование массива."""
        root = et.fromstring(to_xml([1, 2, 3]))
        values = [item.text for item in root.findall("item")]
        self.assertEqual(values, ["1", "2", "3"])

    def test_dictionary(self):
        """Проверяет преобразование словаря."""
        root = et.fromstring(to_xml({"Port": 8080}))
        self.assertEqual(root.findtext("Port"), "8080")

    def test_nested_data(self):
        """Проверяет преобразование вложенных данных."""
        data = {"Server": {"Ports": [80, 443]}}
        root = et.fromstring(to_xml(data))
        items = root.findall("Server/Ports/item")
        self.assertEqual([item.text for item in items], ["80", "443"])

    def test_special_characters(self):
        """Проверяет экранирование специальных символов XML."""
        value = "<text> & data"
        root = et.fromstring(to_xml(value))
        self.assertEqual(root.text, value)


if __name__ == "__main__":
    unittest.main()
