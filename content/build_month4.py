# -*- coding: utf-8 -*-
"""Собирает public/data/month4.json — январь 2027: юниты 8–11 (предметный дизайн) и режим TCF.

Запуск из корня проекта: python3 content/build_month4.py
Устроен так же, как ноябрь и декабрь (см. units_build.py), конструкторы уроков — в jan_common.py.
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from units_build import build  # noqa: E402

build(4, "Январь 2027", "2027-01-01", "2027-01-31", os.path.join(HERE, "..", "public", "data", "month4.json"),
      "Юниты 8–11: лексика дизайна, серии TCF № 1–10, затем ежедневные симуляции. Даты — ориентир: сайт открывает первый незакрытый урок.")
