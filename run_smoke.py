"""Запуск набора дымовых тестов Sauce Demo.

Использование:
    python run_smoke.py             # headless (по умолчанию)
    set HEADLESS=0 && python run_smoke.py   # с открытым окном браузера

Результаты:
    * отчёт unittest печатается в консоль;
    * скриншоты складываются в каталог screenshots/.
"""
from __future__ import annotations

import os
import sys
import unittest

ROOT = os.path.dirname(os.path.abspath(__file__))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)


def main() -> int:
    loader = unittest.TestLoader()
    # Важно сохранить порядок методов test_tc_web_01..11 — он задан именем.
    loader.sortTestMethodsUsing = None
    suite = loader.discover(start_dir=os.path.join(ROOT, "tests"),
                            pattern="test_*.py",
                            top_level_dir=ROOT)
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    raise SystemExit(main())
