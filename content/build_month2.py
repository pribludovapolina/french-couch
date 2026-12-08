# -*- coding: utf-8 -*-
"""Собирает public/data/month2.json — ноябрь 2026 по модели «неделя = юнит».

Запуск из корня проекта: python3 content/build_month2.py
Октябрь собирает build_data.py в month1.json, декабрь — build_month3.py. Общая логика — в units_build.py.

Отличия ноября от октября:
- день — урок в очереди (queue): «Сегодня» открывает первый незакрытый урок, а не дату из календаря;
- у дня есть unit и lesson («1.1»), описание юнита лежит в units;
- новые шаги: doc (документ дня), observe (наблюдение и правило), sprint (TCF-спринт на время),
  course (онлайн-курс TV5), wtext (текст недели), wrap (итог дня / Faites le point);
- новый тип упражнения piece — «кусок текста» для текста недели;
- Pimsleur и домашки-сочинения нет.
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from units_build import build  # noqa: E402

build(2, "Ноябрь 2026", "2026-11-01", "2026-11-30", os.path.join(HERE, "..", "public", "data", "month2.json"),
      "Юниты 1–3 и начало юнита 4. Даты — ориентир: сайт открывает первый незакрытый урок.")
