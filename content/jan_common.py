# -*- coding: utf-8 -*-
"""Январь 2027: общие конструкторы для юнитов 8–11 (предметный дизайн, режим TCF).

Главное в январе — лексика: в каждом уроке шаг «vocab» на 20–25 слов по подтемам, с примером и переводом.
Из слов урока автоматически собираются упражнения: пропуски (вспомнить слово по-русски), сопоставления,
TCF-вопросы на выбор слова в спринте и разминка на слова прошлого урока. Перевод примера идёт в JTR,
так что после ответа сайт показывает перевод фразы.

Ссылки проверены 18.12.2026: серии TCF TV5MONDE 1–11 (tcf_lot_id), симулятор, Ikonet (визуальный словарь),
выпуски France Culture, Википедия. Идентификаторы — ключи прогресса: только дописывать в конец.
"""
import re
import unicodedata

from units_common import W, VF, P, Q, SIM, C, L, G, O, D, T, M, th, sunday  # noqa: F401
from sentences import full_sentence

# Серии « Test d’entraînement au TCF » TV5MONDE: номер серии → tcf_lot_id (серии 12–16 в units_common).
LOT = {1: 58, 2: 57, 3: 56, 4: 45, 5: 52, 6: 53, 7: 47, 8: 42, 9: 43, 10: 44, 11: 50}
TCF_URL = "https://apprendre.tv5monde.com/fr/tcf/test-dentrainement-au-tcf?tcf_lot_id=%d"
IK = "https://www.ikonet.com/fr/ledictionnairevisuel/"
FC = "https://www.radiofrance.fr/franceculture/podcasts/"
WIKI = "https://fr.wikipedia.org/wiki/"
NETFLIX = "Сериал идёт на Netflix: открой его в приложении и включи французскую озвучку и французские субтитры. Ссылку не даю, она зависит от страны."

# Перевод фраз января (ключ — full_sentence() из sentences.py). Пополняется конструкторами ниже.
JTR = {}
VOCAB_IDS = {}


def tr(item, ru):
    """Задание + перевод фразы после ответа."""
    s = full_sentence(item)
    assert s, ("у задания нет французской фразы", item)
    JTR.setdefault(s, ru)
    return item


def Qt(q, o, ru):
    return tr(Q(q, o), ru)


def Ot(q, words, a, ru):
    return tr(O(q, words, a), ru)


def Dt(say, ru):
    return tr(D(say), ru)


def Gt(q, hint, a, ru):
    return tr(G(q, hint, a), ru)


# ---------------------------------------------------------------- слова
ARTS = (("le ", "m"), ("la ", "f"), ("un ", "m"), ("une ", "f"), ("les ", None), ("l’", None), ("se ", None), ("s’", None))


def slug(s):
    s = unicodedata.normalize("NFKD", s.lower().replace("œ", "oe").replace("æ", "ae"))
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def base_of(fr):
    for a, _ in ARTS:
        if fr.startswith(a):
            return fr[len(a):]
    return fr


def gender_of(fr):
    for a, g in ARTS:
        if fr.startswith(a):
            return g
    return None


def find(form, ex):
    m = re.search(r"(?<!\w)" + re.escape(form) + r"(?!\w)", ex, re.I)
    return m


def V(fr, ru, ex, exRu, g=None, form=None):
    """Слово урока. form — как слово стоит в примере (если не совпадает с формой без артикля)."""
    g = g or gender_of(fr)
    form = form or base_of(fr)
    assert find(form, ex), ("в примере нет формы слова", fr, form, ex)
    wid = "w-j-" + slug(base_of(fr))
    assert wid not in VOCAB_IDS, ("слово уже было в январе", fr, VOCAB_IDS[wid])
    VOCAB_IDS[wid] = fr
    JTR.setdefault(ex, exRu)
    return {"id": wid, "fr": fr, "ru": ru, "g": g, "ex": ex, "exRu": exRu, "forms": [form]}


def flat(groups):
    out = []
    for sub, ws in groups:
        for w in ws:
            out.append(dict(w, sub=sub))
    return out


def gap(w):
    """Пропуск в примере: вспомнить французское слово по русскому."""
    m = find(w["forms"][0], w["ex"])
    q = w["ex"][:m.start()] + "___" + w["ex"][m.end():]
    item = G(q, w["ru"], m.group(0))
    s = full_sentence(item)
    if s == w["ex"]:
        return item
    return None


def plural(w):
    return w["fr"].startswith("les ") or w["forms"][0] != base_of(w["fr"]) and w["forms"][0].endswith(("s", "x"))


def choice(w, pool):
    """TCF-вопрос: выбрать слово для пропуска. Отвлекающие — слова того же рода и числа, с подходящей первой буквой."""
    if not w["g"] or w["forms"][0] != base_of(w["fr"]) or " " in w["forms"][0]:
        return None
    m = find(w["forms"][0], w["ex"])
    before = w["ex"][:m.start()]
    elided = before.endswith(("’", "'"))
    vowel = re.compile(r"^[aeiouyhàâéèêîïôûœ]", re.I)
    cands = []
    for x in pool:
        f = x["forms"][0]
        if x["id"] == w["id"] or not x["g"] or x["g"] != w["g"] or f != base_of(x["fr"]) or " " in f or plural(x) != plural(w):
            continue
        if elided != bool(vowel.match(f)) or f.lower() == m.group(0).lower() or f in cands:
            continue
        cands.append(f)
    if len(cands) < 3:
        return None
    # детерминированно: три кандидата, ближайших по списку после слова
    k = sum(map(ord, w["id"])) % len(cands)
    picks = (cands[k:] + cands[:k])[:3]
    q = before + "___" + w["ex"][m.end():]
    item = Q(q, [m.group(0)] + picks)
    return item if full_sentence(item) == w["ex"] else None


def matches(ws, n=5):
    return M("Соедини слово и перевод", [[w["fr"], w["ru"]] for w in ws[:n]])


# ---------------------------------------------------------------- шаги
def vocab_step(minutes, title, links=(), task=None):
    s = {"kind": "vocab", "title": title, "min": minutes,
         "task": task or ("Слова урока по подтемам. 1. Прочитай каждое слово и пример вслух вместе с озвучкой. 2. Закрой рукой перевод и проверь себя. "
                          + ("3. Открой визуальный словарь ниже и найди слова на картинках. 4. " if links else "3. ")
                          + "Нажми «Готово» — слова попадут в карточки.")}
    if links:
        s["links"] = [list(x) for x in links]
    return s


def tcf_series(n, minutes, task=None):
    url = TCF_URL % LOT[n]
    return {"kind": "tcf", "title": "TCF: серия № %d" % n, "min": minutes, "url": url,
            "label": "Открыть серию № %d" % n, "sub": "TV5MONDE · Série d’entraînement n°%d" % n,
            "links": [["Structure de la langue", url + "&competence=SL"], ["Compréhension écrite", url + "&competence=CE"],
                      ["Compréhension orale", url + "&competence=CO"]],
            "task": task or ("Части «Structure de la langue» и «Compréhension écrite», без словаря, с таймером. Потом запиши результат, "
                             "а слова, из-за которых ошиблась, добавь в журнал ниже: «верная фраза — что было не так»."),
            "catch": "Журнал ошибок серии"}


def sim_step(minutes=100, n=None):
    return {"kind": "tcf", "title": "Симуляция TCF и разбор" if not n else "Симуляция TCF #%s и разбор" % n, "min": minutes, "url": SIM,
            "label": "Открыть симулятор TCF", "sub": "TV5MONDE · Test en conditions réelles · 90 мин",
            "task": "90 минут в реальных условиях: без словаря, без пауз, телефон в другой комнате. Потом 10 минут разбора: запиши результат "
                    "(сайт покажет прошлые записи для сравнения) и внеси в журнал слова, из-за которых ошиблась. Вопросы берутся случайно из банка "
                    "на 600 заданий, поэтому со временем будут повторяться — это нормально: отвечай быстрее и проверяй, помнишь ли верный ответ.",
            "compare": True, "catch": "Слова и фразы, на которых ошиблась"}


def fc(path, title, show, dur, task):
    return {"url": FC + path, "title": title, "src": "France Culture · " + show, "dur": dur, "site": "сайт France Culture", "task": task}


def ext(url, title, src, dur, site, task):
    return {"url": url, "title": title, "src": src, "dur": dur, "site": site, "task": task}


def film(title, task, minutes=40):
    return {"kind": "film", "title": title, "min": minutes, "film": title, "where": NETFLIX,
            "task": "Смотри с французской озвучкой и французскими субтитрами. " + task}


# ---------------------------------------------------------------- урок
MODES = {
    # 02.01: первый урок юнита в субботу (120)
    "start": [("review", "Карточки и спираль", 10), ("vocab", None, 30), ("doc", "Текст урока", 25), ("exercises", "Упражнения на слова", 15),
              ("listening", "Подкаст о дизайне", 30), ("wtext", "Текст недели", 5), ("wrap", "Итог дня", 5)],
    # 04–08.01: разгрузка, серии TCF 1–5 (150)
    "light": [("review", "Карточки и спираль", 10), ("vocab", None, 30), ("doc", "Текст урока", 20), ("exercises", "Упражнения на слова", 20),
              ("tcf", None, 45), ("sprint", "TCF-спринт: слова и грамматика", 10), ("wtext", "Текст недели", 10), ("wrap", "Итог дня", 5)],
    # 11–15.01: серии TCF 6–10 и подкаст (210)
    "full": [("review", "Карточки и спираль", 15), ("vocab", None, 30), ("doc", "Текст урока", 25), ("exercises", "Упражнения на слова", 25),
             ("tcf", None, 60), ("sprint", "TCF-спринт: слова и грамматика", 15), ("listening", "Подкаст о дизайне", 25),
             ("wtext", "Текст недели", 10), ("wrap", "Итог дня", 5)],
    # 18–28.01: ежедневная симуляция (210)
    "sim": [("review", "Карточки и спираль", 15), ("vocab", None, 30), ("doc", "Текст урока", 20), ("exercises", "Упражнения на слова", 15),
            ("tcf", None, 100), ("listening", "Короткий выпуск фоном", 15), ("wtext", "Текст недели", 10), ("wrap", "Итог дня", 5)],
}

HUNT_RE = re.compile(r"[A-Za-zÀ-ÖØ-öø-ÿŒœÆæ]+(?:['’][A-Za-zÀ-ÖØ-öø-ÿŒœÆæ]+)*(?:-[A-Za-zÀ-ÖØ-öø-ÿŒœÆæ]+)*")


def tok_key(w):
    return re.sub(r"^(qu|[cdjlmnst])'", "", w.lower().replace("’", "'"))


def make_doc(doc, theme):
    doc = dict(doc)
    forms = doc.pop("hunt")
    toks = [tok_key(m.group(0)) for m in HUNT_RE.finditer(doc["text"])]
    n = sum(t in forms for t in toks)
    missing = [f for f in forms if f not in toks]
    assert not missing, (doc["title"], "в тексте нет слов для охоты", missing)
    doc["hunt"] = {"q": "Охота на слова: нажми в тексте на все слова урока из подтемы «%s». Их %d." % (theme, n), "forms": list(forms)}
    doc.setdefault("listen", "Шаг 1. Послушай текст без перевода и ответь на вопросы. Шаг 2. Открой текст и найди слова урока. "
                             "Шаг 3. Прочитай текст вслух один раз.")
    return doc


def lesson(date, unit, num, mode, topic, groups, doc, hunt_theme, *, prev=(), pool=(), extra=(), pieces=(), grammar=(),
           wtext, wrap, tcf=None, listening=None, links=(), intro=None, start=False, vocab_title=None):
    ws = flat(groups)
    pool = list(ws) + list(pool)
    gaps = [g for g in (gap(w) for w in ws[0::3]) if g]
    m1, m2 = ws[1::3], ws[2::3]
    exercises = [matches(m1)] + gaps[:4] + [matches(m2)] + gaps[4:] + list(extra) + list(pieces)
    sprint = [q for q in (choice(w, pool) for w in m2 + m1) if q][:6] + list(grammar)
    warm = [g for g in (gap(w) for w in list(prev)[1::3]) if g][:5]
    steps = []
    for kind, title, minutes in MODES[mode]:
        if kind == "vocab":
            steps.append(vocab_step(minutes, vocab_title or "Лексика: " + topic, links))
        elif kind == "tcf":
            steps.append(dict(tcf, min=minutes))
        elif kind == "listening":
            steps.append({"kind": "listening", "title": title, "min": minutes, "items": listening})
        else:
            steps.append({"kind": kind, "title": title, "min": minutes})
    d = {"date": date, "type": "учебный", "unit": unit, "lesson": num, "minutes": sum(s["min"] for s in steps)}
    if start:
        d["unitStart"] = True
    d["topic"] = topic
    if intro:
        d["intro"] = intro
    d["steps"] = steps
    if warm:
        d["warmup"] = warm
    d["vocab"] = ws
    d["doc"] = make_doc(doc, hunt_theme)
    d["exercises"] = exercises
    if any(s["kind"] == "sprint" for s in steps):
        assert len(sprint) >= 6, (date, "мало вопросов в спринте", len(sprint))
        d["sprint"] = sprint
    d["wtext"] = wtext
    d["wrap"] = wrap
    return d, ws


def final_day(date, unit, num, topic, words, reading, film_step, wtext, wrap, intro=None):
    """Суббота: текст недели, чтение, серия Abstract, Faites le point (120)."""
    steps = [
        {"kind": "review", "title": "Карточки", "min": 10},
        {"kind": "wtext", "title": "Текст недели: довести до " + words + " слов", "min": 30, "final": True},
        dict({"kind": "reading", "min": 30}, **reading),
        film_step,
        {"kind": "wrap", "title": "Faites le point", "min": 10},
    ]
    d = {"date": date, "type": "финал", "unit": unit, "lesson": num, "minutes": sum(s["min"] for s in steps), "topic": topic}
    if intro:
        d["intro"] = intro
    d.update({"steps": steps, "wtext": wtext, "wrap": wrap})
    return d
