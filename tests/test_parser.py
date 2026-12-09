"""Тестирование конструкций конфигурационного языка."""

import unittest
from decimal import Decimal

from lark.exceptions import LarkError

from src.parser import parse_config


class TestParser(unittest.TestCase):
    """Проверяет синтаксис и обработку значений."""

    def test_integer(self):
        """Проверяет целое число."""
        self.assertEqual(parse_config("42"), Decimal("42"))

    def test_negative_number(self):
        """Проверяет отрицательное число."""
        self.assertEqual(parse_config("-15"), Decimal("-15"))

    def test_decimal(self):
        """Проверяет дробные числа."""
        for value in ("3.14", ".5", "10.", "-.5"):
            with self.subTest(value=value):
                self.assertEqual(parse_config(value), Decimal(value))

    def test_exponent(self):
        """Проверяет экспоненциальную запись."""
        for value in ("2.5e-3", "1E+5", "1e3"):
            with self.subTest(value=value):
                self.assertEqual(parse_config(value), Decimal(value))

    def test_string(self):
        """Проверяет строковое значение."""
        self.assertEqual(parse_config('"Hello world"'), "Hello world")

    def test_empty_string(self):
        """Проверяет пустую строку."""
        self.assertEqual(parse_config('""'), "")

    def test_array(self):
        """Проверяет массив чисел."""
        self.assertEqual(parse_config("#(1 2 3)"), [1, 2, 3])

    def test_mixed_array(self):
        """Проверяет массив разных типов."""
        self.assertEqual(parse_config('#(1 "text")'), [1, "text"])

    def test_empty_array(self):
        """Проверяет пустой массив."""
        self.assertEqual(parse_config("#()"), [])

    def test_dictionary(self):
        """Проверяет словарь."""
        self.assertEqual(parse_config("{Port = 8080,}"), {"Port": 8080})

    def test_empty_dictionary(self):
        """Проверяет пустой словарь."""
        self.assertEqual(parse_config("{}"), {})

    def test_names(self):
        """Проверяет допустимые имена."""
        self.assertEqual(
            parse_config("{_name = 1, Server2 = 2,}"),
            {"_name": 1, "Server2": 2},
        )

    def test_nested_arrays(self):
        """Проверяет вложенные массивы."""
        self.assertEqual(parse_config("#(#(1 2) #(3))"), [[1, 2], [3]])

    def test_nested_dictionaries(self):
        """Проверяет вложенные словари."""
        self.assertEqual(
            parse_config("{Server = {Port = 8080,},}"),
            {"Server": {"Port": 8080}},
        )

    def test_array_in_dictionary(self):
        """Проверяет массив внутри словаря."""
        self.assertEqual(
            parse_config("{Values = #(1 2),}"),
            {"Values": [1, 2]},
        )

    def test_dictionary_in_array(self):
        """Проверяет словарь внутри массива."""
        self.assertEqual(
            parse_config("#({Port = 8080,})"),
            [{"Port": 8080}],
        )

    def test_constant(self):
        """Проверяет объявление и использование константы."""
        self.assertEqual(parse_config("PORT := 8080 $PORT$"), 8080)

    def test_string_constant(self):
        """Проверяет строковую константу."""
        self.assertEqual(
            parse_config('HOST := "localhost" $HOST$'),
            "localhost",
        )

    def test_array_constant(self):
        """Проверяет константу-массив."""
        self.assertEqual(parse_config("DATA := #(1 2) $DATA$"), [1, 2])

    def test_dictionary_constant(self):
        """Проверяет константу-словарь."""
        self.assertEqual(
            parse_config("DATA := {Value = 1,} $DATA$"),
            {"Value": 1},
        )

    def test_constant_reference(self):
        """Проверяет обращение к другой константе."""
        self.assertEqual(parse_config("A := 10 B := $A$ $B$"), 10)

    def test_nested_constant(self):
        """Проверяет константу во вложенной конструкции."""
        self.assertEqual(
            parse_config("A := 10 {Values = #($A$),}"),
            {"Values": [10]},
        )

    def test_unknown_constant(self):
        """Проверяет неизвестную константу."""
        with self.assertRaises(ValueError):
            parse_config("$UNKNOWN$")

    def test_duplicate_constant(self):
        """Проверяет повторное объявление константы."""
        with self.assertRaises(ValueError):
            parse_config("A := 1 A := 2 $A$")

    def test_invalid_syntax(self):
        """Проверяет некорректные конструкции."""
        examples = (
            "{port = 80,}",
            "{Port = 80}",
            "#(1 2",
            "#(1, 2)",
            '"unfinished',
            "1e",
            "+10",
            "",
        )
        for value in examples:
            with self.subTest(value=value):
                with self.assertRaises(LarkError):
                    parse_config(value)


if __name__ == "__main__":
    unittest.main()
