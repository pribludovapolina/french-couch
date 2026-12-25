# -*- coding: utf-8 -*-
"""Общая сборка месяцев по модели «неделя = юнит» (ноябрь — январь).

build_month2.py, build_month3.py и build_month4.py вызывают build(): каждый со своими днями и юнитами.
Все уроки юнитов перечислены в ALL_DAYS / ALL_UNITS: месяц берёт себе дни по датам.
"""
import json, os, sys, collections

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from nov_w1 import UNIT as UNIT1, DAYS as W1, PP_16_17  # noqa: E402
from nov_w2 import UNIT as UNIT2, DAYS as W2, TR as TR2  # noqa: E402
from nov_w3 import UNIT as UNIT3, DAYS as W3, TR as TR3  # noqa: E402
from nov_w4 import UNIT as UNIT4, DAYS as W4, TR as TR4  # noqa: E402
from dec_w2 import UNIT as UNIT5, DAYS as W5, TR as TR5  # noqa: E402
from dec_w3 import UNIT as UNIT6, DAYS as W6, TR as TR6  # noqa: E402
from dec_w4 import UNIT as UNIT7, DAYS as W7, TR as TR7  # noqa: E402
from jan_w1 import UNIT as UNIT8, DAYS as W8  # noqa: E402
from jan_w2 import UNIT as UNIT9, DAYS as W9  # noqa: E402
from jan_w3 import UNIT as UNIT10, DAYS as W10  # noqa: E402
from jan_w4 import UNIT as UNIT11, DAYS as W11  # noqa: E402
from jan_common import JTR  # noqa: E402  (заполняется при импорте недель января)
from reading_quiz import READING  # noqa: E402
from translations import TR as TR0  # noqa: E402
from sentences import full_sentence  # noqa: E402

KINDS = {"review", "doc", "observe", "theory", "exercises", "sprint", "course", "listening", "wtext", "wrap", "tcf", "reading", "film", "vocab"}
ALL_DAYS = W1 + W2 + W3 + W4 + W5 + W6 + W7 + W8 + W9 + W10 + W11
ALL_UNITS = {str(u["id"]): u for u in (UNIT1, UNIT2, UNIT3, UNIT4, UNIT5, UNIT6, UNIT7, UNIT8, UNIT9, UNIT10, UNIT11)}
TR = dict(TR0)
for t in (TR2, TR3, TR4, TR5, TR6, TR7, JTR):
    for k, v in t.items():
        TR.setdefault(k, v)


def number(items, prefix, start=1):
    out = []
    for i, it in enumerate(items, start):
        it = dict(it)
        it["id"] = prefix + str(i)
        out.append(it)
    return out


def prepare(d):
    d = dict(d)
    d["queue"] = True
    d["ready"] = True
    kinds = [s["kind"] for s in d["steps"]]
    assert len(kinds) == len(set(kinds)), (d["date"], "шаг одного вида дважды")
    assert set(kinds) <= KINDS, (d["date"], set(kinds) - KINDS)
    if d["type"] != "выходной":
        assert sum(s["min"] for s in d["steps"]) == d["minutes"], (d["date"], sum(s["min"] for s in d["steps"]), d["minutes"])
    if "warmup" in d:
        d["warmup"] = number(d["warmup"], "s")
    if "exercises" in d:
        d["exercises"] = number(d["exercises"], "e")
    if "sprint" in d:
        d["sprint"] = number(d["sprint"], "t")
    if "doc" in d:
        doc = d["doc"] = dict(d["doc"])
        if doc.get("pre"):
            doc["pre"] = dict(doc["pre"], id="d0")
        doc["quiz"] = number(doc.get("quiz", []), "d")
    if "observe" in d:
        d["observe"] = dict(d["observe"], qs=number(d["observe"]["qs"], "o"))
    if "wtext" in d:
        d["wtext"] = dict(d["wtext"], micro=number(d["wtext"].get("micro", []), "m"))
    steps = []
    for s in d["steps"]:
        s = dict(s)
        if s["kind"] == "reading":
            if "quiz" in s:
                s["quiz"] = number(s["quiz"], "R-")
            else:
                # 14.11: главы 12–15 из reading_quiz.py (в октябре 31.10 был пропущен) + 16–17.
                src = READING["12–15"]
                quiz = [q for q in src["quiz"] if q["type"] == "choice"] + PP_16_17["quiz"] + [q for q in src["quiz"] if q["type"] != "choice"]
                s["gloss"] = src["gloss"] + PP_16_17["gloss"]
                s["quiz"] = number(quiz, "R-")
        steps.append(s)
    d["steps"] = steps
    return d


PREPARED = [prepare(d) for d in ALL_DAYS]

# Шаги, которые рендерят содержимое дня, должны его находить.
NEED = {"doc": "doc", "observe": "observe", "theory": "theory", "exercises": "exercises", "sprint": "sprint", "wtext": "wtext", "wrap": "wrap", "vocab": "vocab"}
for d in PREPARED:
    for s in d["steps"]:
        f = NEED.get(s["kind"])
        assert not f or d.get(f), (d["date"], s["kind"], "нет содержимого")
    if d.get("unit"):
        assert str(d["unit"]) in ALL_UNITS, (d["date"], "нет описания юнита")

dates = [d["date"] for d in PREPARED]
assert dates == sorted(dates) and len(dates) == len(set(dates)), "даты уроков идут не по порядку или повторяются"
lessons = [d["lesson"] for d in PREPARED if d.get("lesson")]
assert len(lessons) == len(set(lessons)), "номер урока повторяется"

# Куски текста недели: часть каркаса должна существовать, ссылки на куски прошлых дней — тоже.
PIECES = {(d["date"], e["id"]) for d in PREPARED for e in d.get("exercises", []) + d.get("wtext", {}).get("micro", []) if e["type"] == "piece"}
for d in PREPARED:
    u = ALL_UNITS.get(str(d.get("unit")))
    for e in d.get("exercises", []) + d.get("wtext", {}).get("micro", []):
        if e["type"] == "piece":
            assert u and any(p["n"] == e["part"] for p in u["parts"]), (d["date"], e["id"], "нет такой части каркаса")
    for ref in d.get("wtext", {}).get("show", []):
        assert tuple(ref) in PIECES, (d["date"], ref)
for u in ALL_UNITS.values():
    assert {p["n"] for p in u["parts"]} <= {e["part"] for d in PREPARED if str(d.get("unit")) == str(u["id"])
                                            for e in d.get("exercises", []) + d.get("wtext", {}).get("micro", []) if e["type"] == "piece"}, \
        ("юнит", u["id"], "в части каркаса нет ни одного куска")

# Перевод фразы после ответа: разминка, упражнения, спринт.
NO_TR = []
for d in PREPARED:
    for k in ("warmup", "exercises", "sprint"):
        for e in d.get(k, []):
            s = full_sentence(e)
            if s and s in TR:
                e["tr"] = TR[s]
            elif s:
                NO_TR.append((d["date"], e["id"], s))


def lexicon(days):
    """Перевод по нажатию: слова уроков (январь), фразы-чанки и словарики чтения."""
    lex = {}
    for d in days:
        for w in d.get("vocab", []):
            for f in w["forms"] + w["fr"].split(" / "):
                f = f.split(" ", 1)[1] if f.split(" ", 1)[0] in ("un", "une", "le", "la", "les") and " " in f else f
                lex.setdefault(f.lower().replace("’", "'"), {"lemma": w["fr"], "ru": w["ru"]})
        for fr, ru in d.get("doc", {}).get("chunks", []):
            lex.setdefault(fr.lower().replace("’", "'"), {"lemma": fr, "ru": ru})
        for s in d["steps"]:
            for fr, ru in s.get("gloss", []):
                base = fr.split(" ", 1)[1] if " " in fr and fr.split(" ", 1)[0] in ("un", "une", "le", "la", "les", "des", "l’", "se") else fr
                lex.setdefault(base.lower().replace("’", "'"), {"lemma": fr, "ru": ru})
    return lex


def build(month, title, first, last, out, note):
    days = [d for d in PREPARED if first <= d["date"] <= last]
    units = {k: u for k, u in ALL_UNITS.items() if any(str(d.get("unit")) == k for d in days)}
    lex = lexicon(days)
    data = {"month": month, "title": title, "start": days[0]["date"], "end": days[-1]["date"], "note": note,
            "units": units, "days": days, "lexicon": lex, "unverified": []}
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)

    ids = collections.Counter()
    for d in days:
        for k in ("warmup", "exercises", "sprint"):
            for e in d.get(k, []):
                ids[(d["date"], e["id"])] += 1
    dup = [k for k, n in ids.items() if n > 1]
    print(title, "· дней", len(days), "· уроков", sum(1 for d in days if d.get("lesson")),
          "· упражнений", sum(len(d.get("exercises", [])) for d in days),
          "· спринт", sum(len(d.get("sprint", [])) for d in days),
          "· кусков текста", sum(1 for p in PIECES if first <= p[0] <= last), "· лексикон", len(lex), "· дубли id", dup or "нет")
    for d in days:
        if d["type"] != "выходной":
            print(d["date"], d.get("lesson"), d["type"], sum(s["min"] for s in d["steps"]), "мин:", " → ".join(s["kind"] for s in d["steps"]))
    miss = [r for r in NO_TR if first <= r[0] <= last]
    if miss:
        print("без перевода (добавить в translations.py или TR недели):")
        for r in miss:
            print("  ", *r)
