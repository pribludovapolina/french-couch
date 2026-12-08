# -*- coding: utf-8 -*-
"""Общие конструкторы для уроков юнитов 2–7 (ноябрь — декабрь).

Ссылки проверены в браузере 08.12.2026: курс TV5 « Mieux se comprendre » (4 модуля по 3 этапа),
каталог TV5 B1 с фильтром по теме, серии TCF 12–16, симулятор, тексты Wikisource.
"""
from nov_w1 import LETTERS, PC, VF, P, Q, video, lesson_steps, SIM, PETIT_PRINCE, SAY_TASKS  # noqa: F401
from h import C, L, G, J, O, D, T, M, th, topic  # noqa: F401

# Formes verbales pour les «кусков текста» (ответ в нижнем регистре, апостроф прямой).
W = "[" + LETTERS + "]+"
FUT = r"\b" + W + r"(rai|ras|ra|rons|rez|ront)\b"
COND = r"\b" + W + r"(rais|rait|rions|riez|raient)\b"

TCF_LOT = {12: 55, 13: 60, 14: 66, 15: 68, 16: 69}

MSC = "https://apprendre.tv5monde.com/fr/exercices/mieux-se-comprendre/"
MSC_STAGES = {
    (1, 1): ("les-defis-de-la-communication-interculturelle", "Qu’est-ce que la communication ?", 16),
    (1, 2): ("les-defis-de-la-communication-interculturelle", "L’ethnocentrisme", 4),
    (1, 3): ("les-defis-de-la-communication-interculturelle", "Les préjugés et les stéréotypes", 12),
    (2, 1): ("la-notion-de-culture", "Qu’est-ce que la culture ?", 8),
    (2, 2): ("la-notion-de-culture", "Les grandes catégories de la culture", 8),
    (2, 3): ("la-notion-de-culture", "La dimension évolutive de la culture", 4),
    (3, 1): ("la-culture-en-action", "Les attitudes culturelles", 16),
    (3, 2): ("la-culture-en-action", "La perception du temps", 12),
    (3, 3): ("la-culture-en-action", "Les modes de communication", 12),
    (4, 1): ("les-competences-interculturelles", "Se connaître", 8),
    (4, 2): ("les-competences-interculturelles", "Comprendre l’autre", 12),
    (4, 3): ("les-competences-interculturelles", "Interagir", 4),
}


def msc(module, stage, extra=""):
    """Шаг курса TV5 « Mieux se comprendre » (B1): модуль и этап по порядку."""
    slug, title, n = MSC_STAGES[(module, stage)]
    return {"url": MSC + slug, "name": "Mieux se comprendre", "stage": "модуль %d · étape 0%d" % (module, stage),
            "task": "Курс TV5MONDE « Mieux se comprendre » (B1): как люди разных культур понимают друг друга — то, с чем сталкиваешься после переезда. "
                    "Сегодня « %s » (%d упражнений). " % (title, n) + extra}


B1 = "https://apprendre.tv5monde.com/fr/exercices/b1-intermediaire?field_theme_target_id="
B1_THEMES = {"société": (499, "Questions de société"), "médias": (492, "Médias"), "travail": (484, "Travail"),
             "logement": (482, "Logement"), "santé": (485, "Santé"), "environnement": (507, "Environnement"),
             "langue": (487, "Langue française"), "histoire": (486, "Histoire"), "vie": (480, "Vie quotidienne")}


def tv5b1(theme, what):
    """Шаг курса: видео TV5 уровня B1 по теме юнита (курсы TV5 по грамматике B1 нет — берём видео с упражнениями)."""
    tid, name = B1_THEMES[theme]
    return {"url": B1 + str(tid), "name": "TV5MONDE B1 · " + name, "stage": "видео с 4 упражнениями",
            "task": "Открой каталог TV5MONDE уровня B1 по теме « %s » и выбери одно видео с пометкой « 4 exercices » "
                    "(не « exercice flash »): посмотри и сделай все упражнения. %s" % (name, what)}


def tcf_step(n, minutes=70, task=None):
    lot = TCF_LOT[n]
    url = "https://apprendre.tv5monde.com/fr/tcf/test-dentrainement-au-tcf?tcf_lot_id=%d" % lot
    return {"kind": "tcf", "title": "TCF: серия № %d" % n, "min": minutes, "url": url,
            "label": "Открыть серию № %d" % n, "sub": "TV5MONDE · Série d’entraînement n°%d" % n,
            "links": [["Structure de la langue", url + "&competence=SL"], ["Compréhension écrite", url + "&competence=CE"],
                      ["Compréhension orale", url + "&competence=CO"]],
            "task": task or ("Сегодня части «Structure de la langue» и «Compréhension écrite», аудирование — по желанию. Без словаря, засекай время. "
                             "Потом запиши результат, а вопросы, где ошиблась, добавь в карточки ниже в виде «верная фраза — что было не так»."),
            "catch": "Журнал ошибок серии"}


def tcf_day_steps(n, course, listening):
    """Пятница юнита: серия TCF, итоговые упражнения, спринт, курс, аудио, текст недели."""
    return [
        {"kind": "review", "title": "Разгон: карточки и спираль", "min": 15},
        tcf_step(n),
        {"kind": "exercises", "title": "Итог недели: упражнения", "min": 20},
        {"kind": "sprint", "title": "TCF-спринт", "min": 15},
        dict({"kind": "course", "title": "Онлайн-курс TV5", "min": 30}, **course),
        {"kind": "listening", "title": "Второе аудио", "min": 35, "items": listening},
        {"kind": "wtext", "title": "Текст недели", "min": 15},
        {"kind": "wrap", "title": "Запас и итог дня", "min": 10},
    ]


def final_steps(words, reading, film_n, film_task):
    """Суббота: текст недели, чтение, серия Lupin, Faites le point (120 минут)."""
    ep = "Lupin, часть %d, серия %d" % ((1, film_n) if film_n <= 5 else (2, film_n - 5))
    return [
        {"kind": "review", "title": "Карточки", "min": 10},
        {"kind": "wtext", "title": "Текст недели: довести до " + words + " слов", "min": 30, "final": True},
        dict({"kind": "reading", "min": 30}, **reading),
        {"kind": "film", "title": ep, "min": 40, "film": ep,
         "where": "Сериал идёт на Netflix: открой его в приложении. Ссылку не даю, она зависит от страны.",
         "task": "Смотри с французскими субтитрами. " + film_task},
        {"kind": "wrap", "title": "Faites le point", "min": 10},
    ]


def sunday(date):
    return {"date": date, "type": "выходной", "minutes": 0, "steps": []}


def listen(id, title, src, dur, task):
    return [dict(video(id, title, src, dur), task=task + " " + SAY_TASKS)]

# Plus-que-parfait: avoir / être в imparfait + причастие (между ними может стоять отрицание или наречие).
PQP = r"\b(avais|avait|avions|aviez|avaient|étais|était|étions|étiez|étaient) (déjà |jamais |pas |plus |rien |bien |)" + W

RFI_JOURNAL = "https://francaisfacile.rfi.fr/fr/podcasts/journal-en-fran%C3%A7ais-facile/"


def rfi(task):
    return [{"url": RFI_JOURNAL, "title": "Journal en français facile — выпуск дня", "src": "RFI", "dur": "10 мин", "site": "сайт RFI", "task": task}]


PARURE = "https://fr.wikisource.org/wiki/Contes_du_jour_et_de_la_nuit_(%C3%A9d._Flammarion,_1885)/La_Parure"
CHEVRE = "https://fr.wikisource.org/wiki/Lettres_de_mon_moulin/La_ch%C3%A8vre_de_monsieur_Seguin"
FENEON = "https://fr.wikisource.org/wiki/Nouvelles_en_trois_lignes"
