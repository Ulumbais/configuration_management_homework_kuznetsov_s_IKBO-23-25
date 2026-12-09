"""Тестирование интерфейса командной строки."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
import os


def run_cli(path):
    """Запускает транслятор с указанным файлом."""
    return subprocess.run(
        [sys.executable, "-m", "src.main", "--input", str(path)],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        env={**os.environ, "PYTHONUTF8": "1"},
    )


class TestMain(unittest.TestCase):
    """Проверяет запуск и обработку ошибок."""

    def test_valid_config(self):
        """Проверяет успешную трансляцию файла."""
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "test.cfg"
            path.write_text("{Port = 8080,}", encoding="utf-8")

            result = run_cli(path)

            self.assertEqual(result.returncode, 0)
            self.assertIn("<Port>8080</Port>", result.stdout)
            self.assertEqual(result.stderr, "")

    def test_missing_file(self):
        """Проверяет обработку отсутствующего файла."""
        with tempfile.TemporaryDirectory() as directory:
            result = run_cli(Path(directory) / "missing.cfg")

            self.assertNotEqual(result.returncode, 0)
            self.assertIn("Ошибка", result.stderr)
            self.assertEqual(result.stdout, "")

    def test_invalid_config(self):
        """Проверяет обработку синтаксической ошибки."""
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "test.cfg"
            path.write_text("#(1 2", encoding="utf-8")

            result = run_cli(path)

            self.assertNotEqual(result.returncode, 0)
            self.assertIn("Ошибка", result.stderr)
            self.assertEqual(result.stdout, "")


if __name__ == "__main__":
    unittest.main()
