# -*- coding: utf-8 -*-
"""Собирает public/data/month3.json — декабрь 2026: юниты 4–7 и симуляция TCF #4.

Запуск из корня проекта: python3 content/build_month3.py
Устроен так же, как ноябрь (см. build_month2.py и units_build.py). Урок 4.1 (30.11) лежит в ноябре.
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from units_build import build  # noqa: E402

build(3, "Декабрь 2026", "2026-12-01", "2026-12-31", os.path.join(HERE, "..", "public", "data", "month3.json"),
      "Юниты 4–7 (B1 → B2) и симуляция TCF #4. Даты — ориентир: сайт открывает первый незакрытый урок.")
