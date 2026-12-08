# -*- coding: utf-8 -*-
"""Декабрь, неделя 2: юнит 5 « Et si… ? » (07–12.12).

Тексты (блог Анны из Монреаля, поезд и Люка, булочная бывшей адвокатессы, форум Марка) написаны для уроков.
Видео и ссылки проверены 08.12.2026. Идентификаторы — ключи прогресса: только дописывать в конец.
"""
from units_common import (W, COND, PQP, VF, P, Q, lesson_steps, listen, rfi, tv5b1, tcf_day_steps, final_steps, sunday,  # noqa: F401
                          PARURE, C, L, G, J, O, D, T, M, th, topic)

UNIT = {
    "id": 5, "name": "Et si… ?",
    "situation": "Сожаления и альтернативы: решения, которые изменили жизнь, и «а что, если бы…».",
    "can": [
        "сказать, что могло бы случиться, но не случилось (conditionnel passé)",
        "построить условие о прошлом: si j’avais su, je serais…",
        "выразить сожаление и упрёк: j’aurais dû, tu aurais pu, je regrette d’avoir…",
        "противопоставить факты: pourtant, même si, malgré, alors que",
        "написать для форума о решении, которое изменило твою жизнь, 120–150 слов — письменное задание 2 формата TCF",
    ],
    "task": "Sur un forum, on vous demande : « Quelle décision a changé votre vie ? » Racontez un choix important que vous avez fait, imaginez ce qui se serait passé "
            "si vous aviez fait autrement et dites ce que vous en pensez aujourd’hui. (120–150 mots)",
    "min": 120, "max": 150, "tcf": 2, "level": "B1, цель — B1+",
    "grammar": "conditionnel passé, si + plus-que-parfait (и смешанные условия), regretter de + infinitif passé, pourtant / même si / malgré / alors que / bien que",
    "parts": [
        {"n": 1, "fr": "Le choix", "ru": "какое решение ты приняла и когда"},
        {"n": 2, "fr": "Pourquoi", "ru": "почему ты так решила"},
        {"n": 3, "fr": "Et si… ?", "ru": "что было бы, если бы ты поступила иначе"},
        {"n": 4, "fr": "Les regrets", "ru": "о чём жалеешь или не жалеешь"},
        {"n": 5, "fr": "Aujourd’hui", "ru": "итог: что думаешь сейчас"},
    ],
}

DAYS = [sunday("2026-12-06")]

# ================================================================ 07.12 · урок 5.1 · conditionnel passé
DAYS.append({
    "date": "2026-12-07", "type": "учебный", "unit": 5, "lesson": "5.1", "minutes": 210, "unitStart": True,
    "topic": "Conditionnel passé: j’aurais dû",
    "steps": lesson_steps(
        listening={"items": listen("Bn11sSjvFKw", "Do the French Have Regrets? Deep Talk With Strangers.", "Easy French", "10:14",
                                   "1. Первый просмотр с французскими субтитрами: для 3 человек запиши, о чём они жалеют (2–5 слов). "
                                   "2. Второй просмотр: выпиши 3 фразы с j’aurais… или je regrette… "
                                   "3. По желанию: ответь вслух на тот же вопрос тремя фразами.")},
        course=tv5b1("société", "Потом найди в упражнениях одну фразу в conditionnel и выпиши её.")),
    "warmup": [
        G("Quand je suis arrivée, il ___ parti.", "être · plus-que-parfait", "était"),
        G("« Je viendrai. » → Il a dit qu’il ___ .", "futur → conditionnel", "viendrait"),
        G("___ m’intéresse, c’est l’histoire.", "то, что (подлежащее)", "Ce qui"),
        G("Je n’ai ___ compris.", "ничего", "rien"),
        G("Si j’avais le temps, je ___ plus.", "lire · conditionnel", "lirais"),
    ],
    "doc": {
        "title": "Si c’était à refaire",
        "who": "Блог Анны, которая год назад переехала в Монреаль. Текст написан для урока: почти все сожаления — в conditionnel passé.",
        "pre": C("Заголовок: « Si c’était à refaire ». О чём будет пост?", ["о том, что автор сделала бы иначе", "о планах на отпуск", "рецепт", "новость о погоде"]),
        "listen": "Шаг 1. Послушай пост без текста и ответь на вопросы TCF. Шаг 2. Открой текст и найди все сожаления.",
        "text": "Il y a un an, je suis partie vivre à Montréal. Aujourd’hui, je suis heureuse ici, mais j’ai quelques regrets. D’abord, j’aurais dû apprendre le français "
                "québécois avant de partir : le premier mois, je ne comprenais rien ! J’aurais aussi aimé découvrir la ville en été : arriver en janvier, par moins vingt "
                "degrés, ce n’était pas une bonne idée. Mes parents m’avaient conseillé d’apporter des vêtements chauds ; j’aurais pu les écouter ! Et puis, je n’aurais "
                "pas dû vendre mon vélo : ici, tout le monde roule, même l’hiver. Ma meilleure amie, elle, serait venue avec moi, mais elle n’avait pas de visa. "
                "Elle aurait adoré cette ville. Bref, je ne regrette pas mon départ. Je regrette juste de ne pas l’avoir mieux préparé.",
        "ru": "Год назад я уехала жить в Монреаль. Сегодня я здесь счастлива, но кое о чём жалею. Во-первых, надо было выучить квебекский французский до отъезда: "
              "первый месяц я ничего не понимала! Ещё мне хотелось бы увидеть город летом: приехать в январе, в минус двадцать, было не лучшей идеей. "
              "Родители советовали мне взять тёплую одежду — могла бы их послушать! И не стоило продавать велосипед: здесь все ездят, даже зимой. "
              "Моя лучшая подруга поехала бы со мной, но у неё не было визы. Ей бы этот город очень понравился. В общем, я не жалею, что уехала. "
              "Жалею только, что плохо подготовилась.",
        "quiz": [
            Q("Où Anna vit-elle depuis un an ?", ["à Montréal", "à Québec", "à Paris", "à Bruxelles"]),
            Q("Quand est-elle arrivée ?", ["en janvier", "en été", "en septembre", "en mai"]),
            Q("Qu’est-ce qu’elle regrette d’avoir vendu ?", ["son vélo", "sa voiture", "ses vêtements chauds", "son appartement"]),
            VF("Anna regrette d’être partie.", 1),
            VF("Son amie n’est pas venue parce qu’elle n’avait pas de visa.", 0),
            VF("Anna a trouvé du travail à Montréal.", 2),
        ],
        "hunt": {"q": "Охота на формы: нажми на причастие каждого conditionnel passé (aurais / serait + …). Их 6.", "forms": ["dû", "aimé", "pu", "venue", "adoré"]},
        "chunks": [["si c’était à refaire", "если бы можно было начать сначала"], ["j’aurais dû apprendre", "мне надо было выучить"], ["j’aurais aimé découvrir", "мне хотелось бы увидеть"],
                   ["par moins vingt degrés", "в минус двадцать"], ["j’aurais pu les écouter", "могла бы их послушать"], ["je n’aurais pas dû vendre", "не стоило продавать"],
                   ["je ne regrette pas mon départ", "я не жалею, что уехала"]],
    },
    "observe": {
        "intro": "Сожаления Анны:",
        "table": [["j’aurais dû apprendre", "мне следовало (но я не…)"], ["j’aurais pu les écouter", "я могла бы (но не…)"],
                  ["j’aurais aimé découvrir la ville en été", "мне хотелось бы (но не вышло)"], ["elle serait venue", "она бы приехала (но не приехала)"]],
        "qs": [dict(C("« J’aurais dû apprendre le français » — Анна выучила его заранее?", ["нет, и жалеет", "да"]), fixed=True),
               G("Elle ___ venue avec moi.", "être в conditionnel", "serait")],
        "rule": "Как образуется conditionnel passé и что он выражает? Ответь одной строкой.",
        "model": "Avoir или être в conditionnel présent + причастие: j’aurais dû, elle serait venue. Так говорят о том, что могло бы случиться в прошлом, но не случилось: "
                 "сожаление (j’aurais dû), упрёк (tu aurais pu), несбывшееся желание (j’aurais aimé).",
    },
    "theory": [
        th("Форма", "Avoir / être в conditionnel présent + причастие. Выбор avoir / être и согласование — как в passé composé.",
           table=[["j’aurais fait", "я бы сделала"], ["tu aurais pu", "ты могла бы"], ["elle serait venue", "она бы пришла"], ["nous serions partis", "мы бы уехали"],
                  ["ils auraient aimé", "им бы хотелось"]]),
        th("Сожаление и упрёк", "J’aurais dû + инфинитив — «надо было»; tu aurais pu — «могла бы (и…)».",
           exs=[["J’aurais dû partir plus tôt.", "Надо было выйти раньше."], ["Tu aurais pu me prévenir !", "Могла бы и предупредить!"], ["Je n’aurais pas dû dire ça.", "Не стоило этого говорить."]]),
        th("Несбывшееся желание", "J’aurais aimé / j’aurais voulu + инфинитив.", exs=[["J’aurais aimé te voir.", "Мне бы хотелось тебя увидеть."]]),
        th("В новостях", "Журналисты используют conditionnel passé для неподтверждённых фактов: «по некоторым данным».",
           exs=[["Le voleur serait parti en Espagne.", "Вор, по некоторым данным, уехал в Испанию."]]),
    ],
    "topics": [topic("t-condpasse", "Conditionnel passé",
                     ("Je … dû partir plus tôt.", ["aurais", "avais", "aurai"]),
                     ("Elle … venue avec plaisir.", ["serait", "aurait", "était"]),
                     ("Tu … pu me prévenir !", ["aurais", "avais", "as"]))],
    "exercises": [
        C("devoir → j’___ (conditionnel passé)", ["aurais dû", "avais dû", "aurai dû"]),
        J("pouvoir (conditionnel passé)", [["j’", "aurais pu"], ["tu", "aurais pu"], ["il", "aurait pu"], ["nous", "aurions pu"], ["vous", "auriez pu"], ["ils", "auraient pu"]],
          q="pouvoir в conditionnel passé: «я могла бы»"),
        G("J’___ dû prendre un parapluie.", "avoir · conditionnel", "aurais"),
        G("Tu aurais ___ me téléphoner !", "pouvoir · причастие", "pu"),
        G("Nous ___ venus, mais nous étions malades.", "être · conditionnel", "serions"),
        G("Elle aurait ___ voyager plus.", "aimer · причастие", "aimé"),
        G("Ils n’___ pas dû partir si tard.", "avoir · conditionnel", "auraient"),
        L("J’aurais aimé venir.", ["j’aimerais venir", "j’aurais aimé venir", "j’avais aimé venir"], 1),
        L("Tu aurais pu me le dire.", ["tu pourrais me le dire", "tu aurais pu me le dire", "tu as pu me le dire"], 1),
        T("Мне надо было начать французский раньше.", "J’aurais dû commencer le français plus tôt.", "J’aurais dû apprendre le français plus tôt.",
          "J’aurais dû commencer à apprendre le français plus tôt.", "J’aurais dû étudier le français plus tôt."),
        T("Ты могла бы меня предупредить!", "Tu aurais pu me prévenir !"),
        O("Собери: «Мне бы хотелось жить у моря»", ["J’aurais", "aimé", "vivre", "au bord de la mer"], "J’aurais aimé vivre au bord de la mer."),
        Q("TCF · Selon la police, le voleur ___ par la fenêtre.", ["serait entré", "aurait entré", "serait entrée", "entrerait-il"]),
        P(1, "Какое важное решение ты приняла? Одна фраза в passé composé с датой.", "En 2025, j’ai décidé de quitter mon travail et de partir en France",
          r"\b(ai|suis) " + W, "passé composé: j’ai décidé / j’ai choisi / je suis partie…", words=(6, 18)),
        P(4, "О чём ты жалеешь? j’aurais dû / j’aurais aimé / je n’aurais pas dû…", "J’aurais dû apprendre le français plus tôt",
          r"\b(aurais|serais) (pas |)" + W, "conditionnel passé: j’aurais dû…", words=(5, 14)),
    ],
    "sprint": [
        Q("Tu ___ me dire que tu venais !", ["aurais pu", "aurais pouvu", "as pouvu", "avais pouvu"]),
        Q("J’___ dû prendre le train.", ["aurais", "étais", "aurait", "aurai"]),
        Q("Elle ___ venue, mais elle était malade.", ["serait", "aurait", "était", "sera"]),
        Q("Nous ___ aimé vous voir.", ["aurions", "serions", "aurons", "aurez"]),
        Q("Vous n’auriez pas ___ partir si tôt.", ["dû", "du", "devoir", "dus"]),
        Q("Avec une voiture, ils ___ partis plus tôt.", ["seraient", "auraient", "serait", "sont"]),
        Q("Selon les témoins, l’homme ___ deux fois.", ["aurait tiré", "tirerait-il", "a tirée", "aurait tirée"]),
        Q("Je n’ai ___ dit.", ["rien", "personne", "que", "aucun"]),
        Q("Il m’a dit qu’il ___ le lendemain.", ["partirait", "partira-t-il", "part-il", "partirais"]),
        Q("Quand je suis arrivée, elle ___ déjà mangé.", ["avait", "était", "aurait", "avaient"]),
    ],
    "wtext": {
        "intro": "Новый юнит — новый текст: решение, которое изменило твою жизнь, и «а что, если бы…». Это снова задание 2 TCF, но для форума. Куски — целые фразы.",
        "micro": [P(2, "Микрозадание: почему это решение было важным? Одна фраза с parce que или car.", "C’était important parce que je voulais changer de vie",
                    r"\b(parce que|parce qu'|car|puisque|puisqu')", "parce que / car", words=(6, 16))],
    },
    "wrap": {"task": "Доделай недоделанное или ещё раз послушай пост Анны и повтори вслух все её сожаления.",
             "can": ["образовать conditionnel passé: aurais / serais + причастие", "сказать «надо было» и «могла бы»: j’aurais dû, tu aurais pu", "сказать о несбывшемся желании: j’aurais aimé"]},
})

# ================================================================ 08.12 · урок 5.2 · si + plus-que-parfait
DAYS.append({
    "date": "2026-12-08", "type": "учебный", "unit": 5, "lesson": "5.2", "minutes": 210,
    "topic": "Si j’avais su…: условие о прошлом",
    "steps": lesson_steps(
        listening={"items": rfi("1. Открой последний выпуск и послушай его дважды: без текста, потом с транскрипцией. "
                                "2. Найди в транскрипции «журналистский» conditionnel (serait, aurait…, «по данным»), если он есть, и выпиши фразу. "
                                "3. Выбери одну новость и придумай к ней фразу « Si…, … » в прошедшем: что было бы, если бы…")},
        course=tv5b1("vie", "Потом придумай к видео одну фразу « Si…, … aurait… »: что было бы иначе.")),
    "warmup": [
        G("J’___ dû partir plus tôt.", "avoir · conditionnel passé", "aurais"),
        G("Tu aurais ___ me prévenir !", "pouvoir · причастие", "pu"),
        G("Elle ___ venue avec plaisir.", "être · conditionnel passé", "serait"),
        G("Si j’avais de l’argent, j’___ une voiture.", "acheter · conditionnel présent", "achèterais"),
        G("Il m’a dit qu’il ___ fatigué.", "согласование времён", "était"),
    ],
    "doc": {
        "title": "Le train que j’ai raté",
        "who": "История из блога: как опоздание на поезд изменило жизнь. Написана для урока: почти каждая фраза — «если бы не…».",
        "pre": C("Заголовок: « Le train que j’ai raté ». О чём история?", ["как случайность изменила жизнь", "как купить билет", "о забастовке на железной дороге", "о путешествии на поезде по Европе"]),
        "listen": "Шаг 1. Послушай без текста и ответь на вопросы. Шаг 2. Открой текст и найди все si.",
        "text": "Le 3 mars 2019, j’ai raté mon train pour Lyon. Si je ne l’avais pas raté, je n’aurais pas attendu deux heures à la gare. Et si je n’avais pas attendu, "
                "je n’aurais pas rencontré Lucas, qui attendait le même train. Nous avons parlé pendant deux heures. S’il n’avait pas eu un livre de Camus dans les mains, "
                "je ne lui aurais peut-être pas parlé ! Aujourd’hui, nous sommes mariés et nous vivons à Lyon. Parfois, je me demande : si j’étais partie à l’heure, "
                "où serais-je maintenant ? Je serais sans doute encore à Paris, dans mon petit studio. Si je n’avais pas raté ce train, ma vie serait complètement différente.",
        "ru": "3 марта 2019 года я опоздала на поезд до Лиона. Если бы я на него не опоздала, мне не пришлось бы ждать два часа на вокзале. А если бы я не ждала, "
              "я бы не встретила Люка, который ждал тот же поезд. Мы проговорили два часа. Если бы у него в руках не было книги Камю, я бы, может, с ним и не заговорила! "
              "Сегодня мы женаты и живём в Лионе. Иногда я думаю: если бы я уехала вовремя, где бы я была сейчас? Наверное, всё ещё в Париже, в своей маленькой студии. "
              "Если бы я не опоздала на тот поезд, моя жизнь была бы совсем другой.",
        "quiz": [
            Q("Pourquoi la narratrice a-t-elle attendu deux heures à la gare ?", ["elle avait raté son train", "son train était en grève", "elle attendait Lucas", "elle avait perdu son billet"]),
            Q("Qu’est-ce que Lucas avait dans les mains ?", ["un livre de Camus", "un café", "un billet pour Paris", "un plan de Lyon"]),
            Q("Où vivent-ils aujourd’hui ?", ["à Lyon", "à Paris", "dans un petit studio", "près de la gare"]),
            VF("Ils ont parlé pendant deux heures.", 0),
            VF("Si elle était partie à l’heure, elle serait sans doute à Lyon aujourd’hui.", 1),
            VF("Lucas travaillait à la gare.", 2),
        ],
        "hunt": {"q": "Охота на формы: нажми на avoir / être сразу после каждого si (s’il, si je…). Их 5.", "forms": ["avais", "avait", "étais"]},
        "chunks": [["rater son train", "опоздать на поезд"], ["si je ne l’avais pas raté", "если бы я на него не опоздала"], ["je n’aurais pas rencontré", "я бы не встретила"],
                   ["à l’heure", "вовремя"], ["où serais-je maintenant ?", "где бы я была сейчас?"], ["sans doute", "наверное, скорее всего"],
                   ["complètement différente", "совсем другая"]],
    },
    "observe": {
        "intro": "Условия о прошлом в истории:",
        "table": [["Si je ne l’avais pas raté, je n’aurais pas attendu.", "si + plus-que-parfait → conditionnel passé: прошлое, которого не было"],
                  ["Si j’étais partie à l’heure, où serais-je maintenant ?", "si + plus-que-parfait → conditionnel présent: последствие сейчас"],
                  ["Si j’avais le temps, je lirais.", "(юнит 2) si + imparfait → conditionnel: воображаемое сейчас"]],
        "qs": [dict(C("« Si je ne l’avais pas raté » — она опоздала на поезд?", ["да, опоздала", "нет"]), fixed=True),
               G("Si tu m’avais appelée, je ___ venue.", "être · conditionnel", "serais")],
        "rule": "Чем «si j’avais» отличается от «si j’avais eu»? Ответь одной строкой.",
        "model": "Si + imparfait → conditionnel présent: воображаемое сейчас (si j’avais de l’argent, j’achèterais). Si + plus-que-parfait → conditionnel passé: "
                 "воображаемое прошлое, которого не было (si j’avais eu de l’argent, j’aurais acheté). Смешанное: прошлое условие, последствие сейчас (si j’avais raté ce train, je serais à Paris).",
    },
    "theory": [
        th("Три типа условий", "Сравни, что стоит после si и в главной части.",
           table=[["Si tu viens, je serai contente.", "реально: présent → futur"], ["Si tu venais, je serais contente.", "воображаемо сейчас: imparfait → conditionnel"],
                  ["Si tu étais venue, j’aurais été contente.", "воображаемо в прошлом: plus-que-parfait → conditionnel passé"]]),
        th("Si + plus-que-parfait", "Условие, которое не выполнилось в прошлом: «если бы тогда…».",
           exs=[["Si j’avais su, je ne serais pas venue.", "Если бы я знала, я бы не пришла."],
                ["Si nous étions partis plus tôt, nous n’aurions pas raté le train.", "Если бы мы вышли раньше, мы бы не опоздали."]]),
        th("Смешанное условие", "Прошлое условие, последствие сейчас: si + plus-que-parfait → conditionnel présent.",
           exs=[["Si j’avais appris le français à l’école, je parlerais mieux aujourd’hui.", "Если бы я учила французский в школе, сейчас говорила бы лучше."]]),
        th("Ловушка", "После si — никакого conditionnel: не « si j’aurais su », а « si j’avais su ». Это самая частая ошибка — её делают даже французы."),
    ],
    "topics": [topic("t-si-passe", "Si + plus-que-parfait",
                     ("Si j’… su, je serais venue.", ["avais", "aurais", "ai"]),
                     ("Si tu étais venue, tu … rencontré Paul.", ["aurais", "avais", "auras"]),
                     ("Si j’avais appris l’anglais, je le … aujourd’hui.", ["parlerais", "parlerai", "parlais"]))],
    "exercises": [
        Q("Si j’___, je serais venue.", ["avais su", "aurais su", "savais", "ai su"]),
        Q("Si tu m’avais écoutée, tu ___ ce problème.", ["n’aurais pas eu", "n’avais pas eu", "n’auras pas", "n’as pas eu"]),
        G("Si nous ___ partis plus tôt, nous n’aurions pas raté le train.", "être · plus-que-parfait", "étions"),
        G("Si elle avait eu le temps, elle ___ venue.", "être · conditionnel passé", "serait"),
        G("S’il ___ beau, nous serions allés à la plage.", "faire · plus-que-parfait", "avait fait"),
        G("Si j’avais gagné au loto, j’___ une maison.", "acheter · conditionnel passé", "aurais acheté"),
        G("Si j’avais appris l’anglais, je le ___ mieux aujourd’hui.", "parler · смешанное: сейчас", "parlerais"),
        L("Si j’avais su, je serais restée.", ["si je savais, je resterais", "si j’avais su, je serais restée", "si je sais, je reste"], 1),
        M("Соедини", [["Si tu viens,", "on ira au cinéma."], ["Si tu venais,", "on irait au cinéma."], ["Si tu étais venue,", "on serait allées au cinéma."],
                      ["Si j’avais appris à conduire,", "j’aurais une voiture aujourd’hui."]]),
        T("Если бы я знала, я бы тебе позвонила.", "Si j’avais su, je t’aurais appelé.", "Si j’avais su, je t’aurais appelée.", "Si j’avais su, je t’aurais téléphoné."),
        T("Если бы мы не опоздали на поезд, мы бы не встретились.", "Si nous n’avions pas raté le train, nous ne nous serions pas rencontrés.",
          "Si on n’avait pas raté le train, on ne se serait pas rencontrés.", "Si nous n’avions pas raté le train, nous ne nous serions pas rencontrées.",
          "Si on n’avait pas raté le train, on ne se serait pas rencontrées."),
        O("Собери: «Если бы ты меня попросила, я бы помогла»", ["Si", "tu me l’avais demandé,", "je t’aurais", "aidée"], "Si tu me l’avais demandé, je t’aurais aidée."),
        Q("TCF · Si l’entreprise avait investi plus tôt, elle ___ moins de difficultés aujourd’hui.", ["aurait", "avait", "aura", "a eu"]),
        P(3, "А что, если бы ты не приняла это решение? Si je n’avais pas…, je …", "Si je n’étais pas partie, je n’aurais pas rencontré mes amis",
          r"^si .*\b(avais|étais)\b.*\b(aurais|serais)\b", "si + plus-que-parfait, потом aurais / serais + причастие", words=(8, 20)),
        P(3, "Последствие сейчас: si + plus-que-parfait, потом conditionnel présent.", "Si j’étais restée à Moscou, je travaillerais encore dans une banque",
          r"^si .*\b(avais|étais)\b.*" + COND, "si + plus-que-parfait, потом conditionnel на -rais", words=(8, 20)),
    ],
    "sprint": [
        Q("Si j’avais su, je ___ .", ["serais venue", "aurais venu", "étais venue", "viendrai"]),
        Q("Si tu ___ plus tôt, tu n’aurais pas raté le bus.", ["étais partie", "serais partie", "partirais", "es partie"]),
        Q("S’il avait fait beau, nous ___ à la plage.", ["serions allés", "aurions allé", "allerions", "étions allés"]),
        Q("Si elle ___ le temps, elle t’aurait aidé.", ["avait eu", "aurait eu", "aurait", "a eu"]),
        Q("Si j’avais étudié, j’___ l’examen.", ["aurais réussi", "avais réussi", "réussissais", "réussirai"]),
        Q("Si j’avais appris le piano, j’en ___ aujourd’hui.", ["jouerais", "aurais joué", "jouais", "jouerai"]),
        Q("Tu ___ pu me prévenir !", ["aurais", "avais", "serais", "aurait"]),
        Q("Selon la radio, le président ___ malade.", ["serait", "sera-t-il", "soit", "était-il"]),
        Q("Personne ___ venu.", ["n’est", "n’a", "est", "a"]),
        Q("C’est exactement ___ je pensais.", ["ce que", "ce qui", "que", "qu’est-ce que"]),
    ],
    "wtext": {
        "intro": "Сегодня в каркас добавилась часть 3: «а что, если бы…».",
        "micro": [P(4, "Микрозадание: упрёк или сожаление — кто-то мог бы поступить иначе: tu aurais pu / mes parents auraient dû…", "Mes amis auraient pu venir me voir plus souvent",
                    r"\b(aurais|aurait|aurions|auriez|auraient|serais|serait|seraient) (pas |)" + W, "conditionnel passé: aurait pu / auraient dû…", words=(5, 14))],
    },
    "wrap": {"task": "Доделай недоделанное или перескажи вслух историю о поезде, начиная каждую фразу с « Si… ».",
             "can": ["построить условие о прошлом: si j’avais su, j’aurais…", "сказать о последствии сейчас: si j’étais restée, je serais…", "не ставить conditionnel после si"]},
})

# ================================================================ 09.12 · урок 5.3 · уступка и противопоставление
DAYS.append({
    "date": "2026-12-09", "type": "учебный", "unit": 5, "lesson": "5.3", "minutes": 210,
    "topic": "Pourtant, même si, malgré, alors que",
    "steps": lesson_steps(
        listening={"items": listen("nMw-ajbpHhs", "E191 S’ennuyer au travail, le secret du bonheur ?", "innerFrench", "29:42",
                                   "1. Слушай первые 15 минут с французскими субтитрами: в чём парадокс, о котором говорят ведущие? Ответь себе одной фразой с pourtant. "
                                   "2. Выпиши 3 фразы с mais, pourtant, même si или alors que. "
                                   "3. По желанию: скажи вслух, скучно ли тебе на работе и почему.")},
        course=tv5b1("travail", "Потом выпиши из видео одну фразу с противопоставлением (mais, pourtant, alors que).")),
    "warmup": [
        G("Si j’avais su, je ___ venue.", "être · conditionnel passé", "serais"),
        G("Si tu ___ partie plus tôt, tu ne l’aurais pas raté.", "être · plus-que-parfait", "étais"),
        G("J’aurais ___ partir plus tôt.", "devoir · причастие", "dû"),
        G("Si j’avais appris à nager, j’___ à la mer aujourd’hui.", "aller · смешанное", "irais"),
        G("Celle ___ a gagné est ma sœur.", "та, кто", "qui"),
    ],
    "doc": {
        "title": "De la robe d’avocate au tablier de boulangère",
        "who": "Сообщение на форуме: бывшая адвокатесса открыла булочную. Текст написан для урока: в нём много «и всё же», «несмотря на», «даже если».",
        "pre": C("Адвокатесса стала булочницей. О чём будет текст?", ["о смене профессии и её цене", "о судебном процессе", "рецепт багета", "о налогах"]),
        "listen": "Шаг 1. Послушай без текста и ответь на вопросы. Шаг 2. Открой текст и найди все противопоставления.",
        "text": "Il y a trois ans, j’ai quitté mon poste d’avocate pour ouvrir une boulangerie à Lyon. Tout le monde m’a dit que c’était une folie. Pourtant, je ne le regrette pas. "
                "Bien sûr, je gagne moins d’argent qu’avant, alors que je travaille beaucoup plus : je me lève à quatre heures ! Malgré la fatigue, je suis plus heureuse. "
                "Même si mes anciens collègues me trouvent folle, j’aime voir les clients sourire le matin. Mon mari, lui, était inquiet au début, mais aujourd’hui il m’aide "
                "le week-end. Au lieu de lire des contrats, je fais du pain : c’est moins prestigieux, mais c’est concret. Bien que ce soit difficile, je referais exactement ce choix.",
        "ru": "Три года назад я ушла с должности адвоката, чтобы открыть булочную в Лионе. Все говорили, что это безумие. И всё же я не жалею. "
              "Конечно, я зарабатываю меньше, чем раньше, хотя работаю гораздо больше: встаю в четыре утра! Несмотря на усталость, я счастливее. "
              "Даже если бывшие коллеги считают меня сумасшедшей, мне нравится видеть, как клиенты улыбаются по утрам. Муж поначалу волновался, а теперь помогает мне по выходным. "
              "Вместо того чтобы читать договоры, я пеку хлеб: это не так престижно, зато конкретно. Хотя это трудно, я бы снова сделала тот же выбор.",
        "quiz": [
            Q("Quel était le métier de la narratrice avant ?", ["avocate", "boulangère", "professeure", "médecin"]),
            Q("Qu’est-ce que les gens pensaient de son projet ?", ["que c’était une folie", "que c’était une excellente idée", "qu’il était trop facile", "rien"]),
            Q("Que fait son mari aujourd’hui ?", ["il l’aide le week-end", "il est avocat à sa place", "il fait le pain tous les jours", "il ne lui parle plus"]),
            VF("Elle gagne plus d’argent qu’avant.", 1),
            VF("Elle se lève très tôt.", 0),
            VF("Elle a des enfants.", 2),
        ],
        "hunt": {"q": "Охота на формы: нажми на слова, которые вводят противопоставление: pourtant, malgré, même (si), alors (que), mais. Их 6.",
                 "forms": ["pourtant", "malgré", "même", "alors", "mais"]},
        "chunks": [["c’était une folie", "это было безумие"], ["je ne le regrette pas", "я не жалею об этом"], ["alors que je travaille plus", "хотя я работаю больше"],
                   ["malgré la fatigue", "несмотря на усталость"], ["même si on me trouve folle", "даже если меня считают сумасшедшей"],
                   ["au lieu de lire des contrats", "вместо того чтобы читать договоры"], ["bien que ce soit difficile", "хотя это трудно"]],
    },
    "observe": {
        "intro": "Противопоставления из сообщения:",
        "table": [["Tout le monde m’a dit que c’était une folie. Pourtant, je ne le regrette pas.", "pourtant — «и всё же», начинает новую фразу"],
                  ["Je gagne moins, alors que je travaille plus.", "alors que — «тогда как, хотя»: контраст двух фактов"],
                  ["Malgré la fatigue, je suis heureuse.", "malgré + существительное — «несмотря на»"],
                  ["Même si on me trouve folle, j’aime…", "même si + обычное время — «даже если»"],
                  ["Bien que ce soit difficile, …", "bien que + subjonctif — «хотя» (subjonctif — на следующей неделе)"]],
        "qs": [C("После malgré идёт…", ["существительное", "целая фраза"]), dict(C("После « même si » ставится…", ["обычное время: présent, imparfait", "conditionnel"]), fixed=True)],
        "rule": "Чем malgré отличается от même si? Ответь одной строкой.",
        "model": "Malgré + существительное (malgré la pluie). Même si, alors que + обычная фраза в индикативе (même s’il pleut). Pourtant, cependant — «тем не менее», начинают новую фразу. "
                 "Bien que требует subjonctif: bien que ce soit difficile.",
    },
    "theory": [
        th("Противопоставление", "Два факта, которые как будто не сочетаются.",
           table=[["mais", "но"], ["pourtant / cependant", "и всё же, тем не менее"], ["alors que", "тогда как, хотя"], ["au lieu de + инфинитив", "вместо того чтобы"]]),
        th("Уступка", "Несмотря на что-то, результат тот же.",
           table=[["malgré + существительное", "malgré la pluie — несмотря на дождь"], ["même si + индикатив", "même s’il pleut — даже если идёт дождь"],
                  ["bien que + subjonctif", "bien qu’il pleuve — хотя идёт дождь"]]),
        th("Même si и conditionnel", "После même si, как после si, conditionnel не ставят: même si j’avais de l’argent, je ne l’achèterais pas."),
        th("Bien que: три заготовки", "Subjonctif будет в юните 6. Пока запомни готовые формы: bien que ce soit (хотя это…), bien qu’il y ait (хотя есть…), bien que j’aie (хотя у меня есть…)."),
    ],
    "topics": [topic("t-concession", "Pourtant, malgré, même si",
                     ("… la pluie, nous sommes sortis.", ["Malgré", "Même si", "Pourtant"]),
                     ("… il pleut, je sors.", ["Même s’", "Malgré", "Pourtant"]),
                     ("Il est riche. …, il n’est pas heureux.", ["Pourtant", "Malgré", "Même si"]))],
    "exercises": [
        Q("Il pleut. ___, nous sortons.", ["Pourtant", "Malgré", "Même si", "Alors que"]),
        Q("___ la pluie, le match a eu lieu.", ["Malgré", "Même si", "Pourtant", "Bien que"]),
        Q("Je l’aime bien, ___ il est un peu bizarre.", ["même s’", "malgré", "pourtant", "au lieu d’"]),
        G("Elle travaille beaucoup, ___ son frère ne fait rien.", "тогда как", "alors que"),
        G("___ de regarder la télé, lis un livre !", "вместо того чтобы", "Au lieu"),
        G("Même ___ tu ne veux pas, tu dois venir.", "даже если", "si"),
        G("___ la fatigue, elle a continué.", "несмотря на", "Malgré"),
        G("Bien que ce ___ difficile, je continue.", "être · заготовка", "soit"),
        L("Malgré le froid, nous sommes sortis.", ["malgré le froid", "même s’il fait froid", "parce qu’il fait froid"], 0),
        T("Несмотря на дождь, мы пошли гулять.", "Malgré la pluie, nous sommes allés nous promener.", "Malgré la pluie, on est allés se promener.",
          "Malgré la pluie, nous sommes allées nous promener.", "Malgré la pluie, on est allées se promener.", "Malgré la pluie, nous sommes sortis nous promener.",
          "Malgré la pluie, nous sommes sortis."),
        T("Даже если ты не согласна, я уезжаю.", "Même si tu n’es pas d’accord, je pars."),
        O("Собери: «Он работает, тогда как я отдыхаю»", ["Il", "travaille", "alors que", "je", "me repose"], "Il travaille alors que je me repose."),
        Q("TCF · ___ ses efforts, il n’a pas obtenu le poste.", ["Malgré", "Bien que", "Même si", "Pourtant"]),
        P(2, "Почему ты всё равно так решила? malgré / même si / pourtant.", "Même si c’était risqué, j’ai décidé de partir",
          r"\b(malgré|même si|même s'|pourtant|bien que|bien qu'|alors que|alors qu')", "malgré / même si / pourtant / alors que", words=(6, 16)),
        P(5, "Контраст тогда и сейчас: alors que.", "Avant, je travaillais seule, alors que maintenant j’ai une équipe", r"\balors (que|qu')", "alors que + фраза", words=(8, 18)),
    ],
    "sprint": [
        Q("___ la neige, les trains roulent.", ["Malgré", "Même si", "Bien que", "Pourtant"]),
        Q("Il est riche ; ___, il n’est pas heureux.", ["pourtant", "malgré", "même si", "bien que"]),
        Q("___ il fait froid, je vais nager.", ["Même s’", "Malgré", "Pourtant", "Au lieu d’"]),
        Q("Elle parle trois langues ___ son frère n’en parle qu’une.", ["alors que", "malgré", "pourtant que", "même"]),
        Q("___ de te plaindre, aide-moi !", ["Au lieu", "Malgré", "Même si", "Bien que"]),
        Q("Bien que ce ___ cher, je l’achète.", ["soit", "est", "sera", "serait"]),
        Q("Si j’avais su, je ___ venue.", ["serais", "aurais", "étais", "suis"]),
        Q("J’___ dû t’écouter.", ["aurais", "serais", "aurai", "ai"]),
        Q("Ceux ___ veulent partir peuvent partir.", ["qui", "que", "dont", "où"]),
        Q("Je n’ai vu ___ hier soir.", ["personne", "rien de", "pas personne", "aucun"]),
    ],
    "wtext": {
        "intro": "Сегодня соединяем куски и отвечаем на вопросы «журналиста».",
        "show": [["2026-12-07", "e14"], ["2026-12-08", "e14"]],
        "micro": [P(3, "Микрозадание: соедини решение и «а если бы» одной фразой со связкой mais / pourtant / alors que.",
                    "J’ai quitté mon travail en 2025, mais si j’étais restée, je serais encore malheureuse", r"\b(mais|pourtant|alors que|alors qu')",
                    "mais / pourtant / alors que", words=(10, 24))],
        "dialog": {"title": "Диалог с Claude: интервью «а если бы…?»",
                   "note": "По желанию — голосом. Скопируй запрос, вставь в Claude и отвечай по одной-две фразы.",
                   "prompt": "Давай разыграем интервью на французском (уровень B1). Ты — журналистка радио Inès, ты делаешь передачу « Le choix de ma vie ». "
                             "Ты расспрашиваешь меня о важном решении в моей жизни: что я выбрала, почему, о чём жалею, и задаёшь вопросы «а что, если бы…» "
                             "(Et si vous étiez restée… ? Qu’est-ce que vous auriez fait si… ?). "
                             "Правила: по одному вопросу за раз. После каждой моей реплики сначала одной строкой по-русски исправь мои ошибки (если их нет — напиши «без ошибок»); "
                             "особенно следи за si + plus-que-parfait (никакого conditionnel после si) и за conditionnel passé. Через 8 вопросов поблагодари меня "
                             "и дай по-русски 3 совета. Начни: « Bonjour et bienvenue ! Alors, quel choix a changé votre vie ? »"},
    },
    "wrap": {"task": "Доделай недоделанное или перечитай сообщение булочницы вслух.",
             "can": ["противопоставить: pourtant, alors que, au lieu de", "уступить: malgré + существительное, même si + фраза", "сказать «хотя это трудно»: bien que ce soit difficile"]},
})

# ================================================================ 10.12 · урок 5.4 · сожаления, образец текста
DAYS.append({
    "date": "2026-12-10", "type": "учебный", "unit": 5, "lesson": "5.4", "minutes": 210,
    "topic": "Je regrette d’avoir…, si seulement…",
    "steps": lesson_steps(
        listening={"items": listen("yBetkFFywds", "It’s Time to Change Your Life — Slow French Conversation (A2–B1)", "The Cozy French", "21:46",
                                   "1. Слушай первые 12 минут с французскими субтитрами: какие перемены обсуждают собеседники? Запиши 3 по-французски. "
                                   "2. Выпиши 2 фразы с si или с conditionnel. "
                                   "3. По желанию: расскажи вслух, что бы ты изменила в своей жизни, тремя фразами.")},
        course=tv5b1("langue", "Потом сформулируй одну фразу « Si j’avais su…, j’aurais… » о своём французском.")),
    "warmup": [
        G("___ la pluie, nous sommes sortis.", "несмотря на", "Malgré"),
        G("Il est riche. ___, il n’est pas heureux.", "и всё же", "Pourtant", "Cependant"),
        G("Même ___ tu ne veux pas, viens.", "даже если", "si"),
        G("Elle travaille ___ moi, je dors.", "тогда как", "alors que"),
        G("Si tu m’avais appelée, je ___ venue.", "être · conditionnel passé", "serais"),
    ],
    "doc": {
        "title": "Forum : une décision qui a changé ma vie",
        "who": "Ответ Марка на форуме — образец текста недели: те же 5 частей, что в твоём каркасе. Написан для урока.",
        "pre": C("Форум « Une décision qui a changé ma vie ». Что будет в ответе Марка?", ["рассказ о выборе и «а если бы…»", "реклама банка", "рецепт", "новость о спорте"]),
        "listen": "Шаг 1. Послушай без текста и ответь на вопросы. Шаг 2. Открой текст и найди 5 частей: выбор, почему, а если бы, сожаления, сегодня.",
        "text": "En 2015, j’ai refusé un poste à New York. Je voulais rester près de ma mère, qui était malade. Mes amis m’ont trouvé fou : c’était le travail de mes rêves ! "
                "Pourtant, je ne regrette pas de l’avoir refusé. Si j’étais parti, je n’aurais pas passé ses dernières années avec elle. Et si j’avais accepté ce poste, "
                "je n’aurais jamais rencontré ma femme, qui travaillait dans le petit bureau en face du mien ! Bien sûr, parfois je me demande : si j’avais dit oui, "
                "est-ce que je serais plus riche aujourd’hui ? Peut-être. Mais je serais sûrement moins heureux. Si seulement j’avais su à l’époque que c’était le bon choix, "
                "j’aurais moins douté !",
        "ru": "В 2015 году я отказался от должности в Нью-Йорке. Я хотел остаться рядом с мамой, которая болела. Друзья сочли меня сумасшедшим: это была работа моей мечты! "
              "И всё же я не жалею, что отказался. Если бы я уехал, я бы не провёл с ней её последние годы. А если бы я согласился на эту работу, "
              "я бы никогда не встретил жену, которая работала в маленьком офисе напротив моего! Конечно, иногда я спрашиваю себя: если бы я сказал «да», "
              "был бы я сейчас богаче? Может быть. Но наверняка менее счастлив. Если бы я только знал тогда, что это правильный выбор, я бы меньше сомневался!",
        "quiz": [
            Q("Qu’est-ce que Marc a refusé en 2015 ?", ["un poste à New York", "un mariage", "un appartement", "un voyage"]),
            Q("Pourquoi a-t-il refusé ?", ["pour rester près de sa mère malade", "il avait peur de l’avion", "il ne parlait pas anglais", "sa femme ne voulait pas partir"]),
            Q("Où travaillait sa future femme ?", ["dans le bureau en face du sien", "à New York", "à l’hôpital", "chez sa mère"]),
            VF("Marc regrette son choix.", 1),
            VF("Marc pense qu’il serait peut-être plus riche aujourd’hui.", 0),
            VF("Marc a des enfants.", 2),
        ],
        "hunt": {"q": "Охота на формы: нажми на avoir / être сразу после каждого si. Их 4.", "forms": ["étais", "avais"]},
        "chunks": [["refuser un poste", "отказаться от должности"], ["le travail de mes rêves", "работа моей мечты"], ["je ne regrette pas de l’avoir refusé", "не жалею, что отказался"],
                   ["en face du mien", "напротив моего"], ["je me demande", "я спрашиваю себя"], ["si seulement j’avais su", "если бы я только знал"],
                   ["le bon choix", "правильный выбор"], ["douter", "сомневаться"]],
    },
    "observe": {
        "intro": "Сожаления и «если бы» у Марка:",
        "table": [["je ne regrette pas de l’avoir refusé", "regretter de + infinitif passé: avoir / être + причастие"],
                  ["si j’étais parti, je n’aurais pas passé…", "si + plus-que-parfait → conditionnel passé"],
                  ["si j’avais dit oui, je serais plus riche aujourd’hui", "смешанное: последствие сейчас"], ["si seulement j’avais su !", "si seulement — «если бы только»"]],
        "qs": [G("Je regrette de ne pas ___ venue.", "être · infinitif passé", "être"), C("« Si seulement j’avais su ! » — это…", ["сожаление", "план", "совет"])],
        "rule": "Как сказать «жалею, что сделала» и «жалею, что не сделала»? Ответь одной строкой.",
        "model": "Regretter de + infinitif passé: je regrette d’avoir dit ça, je regrette d’être partie. С отрицанием ne pas стоят вместе перед avoir / être: "
                 "je regrette de ne pas avoir appris. Si seulement + plus-que-parfait — «если бы только…».",
    },
    "theory": [
        th("Infinitif passé", "Avoir / être + причастие. После regretter de, après, être content de, merci de.",
           table=[["regretter d’avoir dit", "жалеть, что сказала"], ["regretter d’être partie", "жалеть, что уехала"], ["après avoir mangé", "поев"], ["après être arrivée", "приехав"]]),
        th("С отрицанием", "Ne pas ставятся вместе перед avoir / être.",
           exs=[["Je regrette de ne pas avoir appris le piano.", "Жалею, что не научилась играть на пианино."], ["Elle regrette de ne pas être venue.", "Она жалеет, что не пришла."]]),
        th("Si seulement", "«Если бы только» — сожаление одной фразой.",
           exs=[["Si seulement j’avais su !", "Если бы я только знала!"], ["Si seulement il faisait beau !", "Если бы только была хорошая погода! (сейчас)"]]),
        th("Вся система si", "Si + présent → futur; si + imparfait → conditionnel; si + plus-que-parfait → conditionnel passé (или présent, если последствие сейчас). "
                             "Это любимая тема «структур языка» TCF."),
    ],
    "topics": [topic("t-regret", "Regretter de, si seulement",
                     ("Je regrette d’… parti si vite.", ["être", "avoir", "été"]),
                     ("Je regrette de ne pas … appris.", ["avoir", "être", "eu"]),
                     ("Si seulement j’… su !", ["avais", "aurais", "ai"]))],
    "exercises": [
        Q("Je regrette d’___ parti si vite.", ["être", "avoir", "été", "étais"]),
        Q("Elle regrette de ne pas ___ appris l’espagnol.", ["avoir", "être", "eu", "a"]),
        G("Après ___ mangé, nous sommes sortis.", "avoir · infinitif passé", "avoir"),
        G("Je ne regrette pas d’___ venue.", "être · infinitif passé", "être"),
        G("Si seulement j’___ su !", "savoir · plus-que-parfait", "avais"),
        G("Si tu étais venue, tu ___ rencontré mes amis.", "avoir · conditionnel passé", "aurais"),
        G("Si j’avais accepté ce poste, je ___ à New York aujourd’hui.", "vivre · смешанное", "vivrais"),
        L("Je regrette de ne pas être venue.", ["je regrette de ne pas venir", "je regrette de ne pas être venue", "je ne regrette pas d’être venue"], 1),
        T("Я жалею, что не выучила английский.", "Je regrette de ne pas avoir appris l’anglais.", "Je regrette de ne pas avoir étudié l’anglais."),
        T("Если бы я только знала!", "Si seulement j’avais su !"),
        O("Собери: «Он не жалеет, что отказался от этой должности»", ["Il", "ne regrette pas", "d’avoir", "refusé ce poste"], "Il ne regrette pas d’avoir refusé ce poste."),
        Q("TCF · Si nous avions réservé, nous ___ une table maintenant.", ["aurions", "aurons", "avions", "aurions eu"]),
        P(4, "Сожаление про себя: je regrette de (ne pas) avoir / être…", "Je regrette de ne pas avoir appris le français à l’école",
          r"\bregrette (de |d')(ne pas |n'|)(avoir|être)\b", "regretter de + avoir / être + причастие", words=(6, 16)),
        P(5, "Итог: если бы ты не сделала этот выбор, какой была бы твоя жизнь сейчас?", "Si je n’avais pas fait ce choix, je serais moins heureuse aujourd’hui",
          r"^si .*\b(avais|étais)\b.*" + COND, "si + plus-que-parfait → conditionnel présent", words=(8, 20)),
    ],
    "sprint": [
        Q("Je regrette d’___ dit ça.", ["avoir", "être", "eu", "avais"]),
        Q("Après ___ arrivée, elle a appelé sa mère.", ["être", "avoir", "étant", "été"]),
        Q("Si seulement tu ___ là !", ["étais", "serais", "seras", "es"]),
        Q("Si j’avais pris le train, je ___ déjà arrivée.", ["serais", "aurais", "étais", "suis"]),
        Q("Si tu avais travaillé, tu ___ ton examen.", ["aurais réussi", "avais réussi", "réussissais", "réussis"]),
        Q("Si j’avais de l’argent, je ___ le tour du monde.", ["ferais", "fairais", "ferai", "faisais"]),
        Q("Malgré ___, il est venu.", ["la pluie", "qu’il pleuve", "il pleut", "pleuvoir"]),
        Q("Même s’il ___, je sortirai.", ["pleut", "pleuvrait", "pleuve", "pleuvra"]),
        Q("Elle ___ dû partir plus tôt.", ["aurait", "serait", "aurais", "seraient"]),
        Q("___ n’a appelé ce matin.", ["Personne", "Rien", "Aucun", "Jamais"]),
    ],
    "wtext": {
        "intro": "Разбор образца: так Марк пишет части 1–3. Замени подчёркнутые детали своими.",
        "model": "En 2015, j’ai refusé [un poste à New York]. Je voulais [rester près de ma mère]. Si j’étais parti, [je n’aurais pas passé ses dernières années avec elle].",
        "micro": [
            P(1, "Деталь 1: твой выбор — дата и что ты сделала.", "En 2024, j’ai accepté un travail en France", r"\b(ai|suis) " + W, "passé composé", words=(5, 14)),
            P(2, "Деталь 2: чего ты тогда хотела — je voulais / j’avais envie de / je rêvais de…", "Je voulais vivre dans un pays francophone",
              r"\b(voulais|avais envie|rêvais|espérais|cherchais)\b", "je voulais / j’avais envie de / je rêvais de…", words=(5, 14)),
        ],
    },
    "wrap": {"task": "Доделай недоделанное или перечитай ответ Марка и свой каркас вслух.",
             "can": ["сказать «жалею, что (не) сделала»: je regrette de (ne pas) avoir…", "сказать «если бы только…»", "выбрать время после si во всех трёх типах условий"]},
})

# ================================================================ 11.12 · урок 5.5 · TCF-день
DAYS.append({
    "date": "2026-12-11", "type": "учебный", "unit": 5, "lesson": "5.5", "minutes": 210,
    "topic": "TCF-день: серия № 14 и итог недели",
    "steps": tcf_day_steps(14, tv5b1("environnement", "Потом придумай одну фразу « Si on avait…, on aurait… » о теме видео."),
                           listen("cXssr8PPRp0", "What Makes The French Happy? | Easy French 241", "Easy French", "8:50",
                                  "1. Посмотри с французскими субтитрами: для 4 человек запиши, что делает их счастливыми. "
                                  "2. Выпиши 2 фразы с même si, pourtant или mais. 3. Shadowing: повтори вслух 5 ответов вслед за людьми.")),
    "warmup": [
        G("Je regrette d’___ dit ça.", "avoir · infinitif passé", "avoir"),
        G("Si seulement j’___ su !", "savoir · plus-que-parfait", "avais"),
        G("Si j’avais pris le bus, je ___ arrivée à l’heure.", "être · conditionnel", "serais"),
        G("___ de dormir, travaille !", "вместо того чтобы", "Au lieu"),
        G("Même s’il ___, je viendrai.", "pleuvoir · présent", "pleut"),
    ],
    "exercises": [
        Q("Si j’___ su, je ne serais pas venue.", ["avais", "aurais", "ai", "avait"]),
        Q("Tu ___ me prévenir !", ["aurais pu", "avais pouvu", "pourras", "as pouvu"]),
        G("Si nous étions partis plus tôt, nous n’___ pas raté le train.", "avoir · conditionnel passé", "aurions"),
        G("Si j’avais appris le russe enfant, je le ___ mieux aujourd’hui.", "parler · смешанное", "parlerais"),
        G("___ la neige, l’avion a décollé.", "несмотря на", "Malgré"),
        G("Il pleut ; ___, je vais courir.", "и всё же", "pourtant", "cependant"),
        G("Elle dort ___ moi, je travaille.", "тогда как", "alors que"),
        G("Je regrette de ne pas ___ venue.", "être · infinitif passé", "être"),
        G("Même ___ tu as raison, tu dois t’excuser.", "даже если", "si"),
        T("Если бы я знала, я бы осталась.", "Si j’avais su, je serais restée."),
        D("Si j’avais su, je serais partie plus tôt."),
        O("Собери: «Вместо того чтобы жаловаться, действуй»", ["Au lieu de", "te plaindre,", "agis"], "Au lieu de te plaindre, agis."),
    ],
    "sprint": [
        Q("Si tu m’avais écoutée, tu ___ moins de problèmes.", ["aurais eu", "avais eu", "auras", "as eu"]),
        Q("S’il ___, nous serions sortis.", ["avait fait beau", "aurait fait beau", "fera beau", "ferait beau"]),
        Q("J’aurais ___ te voir.", ["aimé", "aimer", "aimée", "aimais"]),
        Q("___ ses efforts, elle a échoué.", ["Malgré", "Bien que", "Même si", "Pourtant"]),
        Q("Il travaille ___ je me repose.", ["alors que", "malgré", "pourtant", "au lieu de"]),
        Q("Bien qu’il ___ tard, je reste.", ["soit", "est", "sera", "serait"]),
        Q("Je regrette d’___ menti.", ["avoir", "être", "eu", "avais"]),
        Q("Elle a dit qu’elle ___ déjà mangé.", ["avait", "a", "aurait", "était"]),
        Q("Je ne connais ___ ici.", ["personne", "pas personne", "rien", "aucun"]),
        Q("Ceux ___ ont fini peuvent sortir.", ["qui", "que", "dont", "ce qui"]),
    ],
    "wtext": {
        "intro": "Перед субботой: итог текста.",
        "micro": [P(5, "Микрозадание: сегодня ты довольна своим выбором? Malgré / même si / pourtant.", "Aujourd’hui, malgré les difficultés, je suis contente de mon choix",
                    r"\b(malgré|même si|même s'|pourtant|bien que|bien qu'|alors que|alors qu')", "malgré / même si / pourtant", words=(8, 18))],
    },
    "wrap": {"task": "Доделай недоделанное. Вопросы серии, где ошиблась, — в карточки.",
             "can": ["сделать «структуры языка» и чтение TCF на время", "разобрать свои ошибки и превратить их в карточки"]},
})

# ================================================================ 12.12 · урок 5.6 · финал юнита
PARURE_2 = {
    "gloss": [["remplacer", "заменить"], ["un joaillier", "ювелир"], ["emprunter de l’argent", "занимать деньги"], ["les dettes", "долги"],
              ["une mansarde", "мансарда, каморка под крышей"], ["laver la vaisselle", "мыть посуду"], ["vieillir", "стареть"], ["les mains rouges", "красные, натруженные руки"],
              ["les Champs-Élysées", "Елисейские поля"], ["fausse", "поддельная"], ["valoir", "стоить"], ["cinq cents francs", "пятьсот франков"]],
    "quiz": [
        C("Что сделали Луазели, когда не нашли ожерелье?", ["купили такое же у ювелира", "признались подруге", "обратились в полицию"]),
        C("Сколько стоило новое ожерелье?", ["тридцать шесть тысяч франков", "четыреста франков", "пятьсот франков"]),
        C("Как они расплачивались с долгами?", ["десять лет тяжело работали", "продали дом", "выиграли в лотерею"]),
        C("Как изменилась Матильда?", ["постарела и стала бедной, грубоватой женщиной", "стала богатой дамой", "уехала из Парижа"]),
        C("Где она встретила госпожу Форестье через десять лет?", ["на Елисейских полях", "на балу", "у ювелира"]),
        C("Что она узнала в конце?", ["что ожерелье было поддельным и стоило не больше пятисот франков", "что подруга знала о потере", "что ожерелье нашлось"]),
    ],
}

DAYS.append({
    "date": "2026-12-12", "type": "финал", "unit": 5, "lesson": "5.6", "minutes": 120,
    "topic": "Финал юнита: решение, которое изменило жизнь, Мопассан, Lupin",
    "steps": final_steps("120–150",
                         dict({"title": "Maupassant, « La Parure » (2)", "book": "Мопассан, « La Parure »", "part": "вторая половина — до конца",
                               "url": PARURE, "label": "Открыть текст (Wikisource)",
                               "task": "Дочитай рассказ: его конец — один из самых известных во французской литературе. После чтения ответь себе одной фразой: "
                                       "что было бы, si Mathilde avait dit la vérité à son amie ? — с si + plus-que-parfait и conditionnel passé."}, **PARURE_2),
                         5, "Лови сожаления и «если бы»: j’aurais dû, si j’avais su… — выпиши 5 фраз в поле ниже."),
    "wtext": {
        "intro": "Сайт собрал твои куски за неделю в черновик. Доведи его до 120–150 слов: выбор, причины, «а если бы», сожаления и итог. "
                 "Потом скопируй запрос для Claude, исправь 3 места, которые он отметит, и прочитай текст вслух.",
        "checklist": ["начало для форума: какой выбор и когда (passé composé)", "почему ты так решила: je voulais… parce que…",
                      "«а что, если бы»: минимум 2 фразы si + plus-que-parfait", "одно смешанное условие: …, je serais aujourd’hui…",
                      "сожаление: j’aurais dû / je regrette de (ne pas) avoir…", "противопоставление: pourtant, même si, malgré или alors que",
                      "вывод: что ты думаешь сегодня", "никакого conditionnel сразу после si", "от 120 до 150 слов"],
    },
    "wrap": {"task": "Итог юнита. Отметь, что получается. Что не получается — повторится спиралью в следующих юнитах.",
             "unit": True, "can": ["прочитать свой текст вслух без запинок"]},
})

# Перевод фразы после ответа (разминка, упражнения, спринт); ключ — full_sentence() из sentences.py.
TR = {
    "Quand je suis arrivée, il était parti.": "Когда я пришла, он уже ушёл.",
    "J’aurais dû prendre un parapluie.": "Надо было взять зонт.",
    "Tu aurais pu me téléphoner !": "Могла бы и позвонить!",
    "Nous serions venus, mais nous étions malades.": "Мы бы пришли, но мы болели.",
    "Elle aurait aimé voyager plus.": "Ей бы хотелось больше путешествовать.",
    "Ils n’auraient pas dû partir si tard.": "Им не стоило уходить так поздно.",
    "J’aurais aimé venir.": "Мне бы хотелось прийти.",
    "Tu aurais pu me le dire.": "Могла бы мне и сказать.",
    "J’aurais aimé vivre au bord de la mer.": "Мне бы хотелось жить у моря.",
    "Selon la police, le voleur serait entré par la fenêtre.": "По данным полиции, вор проник через окно.",
    "Tu aurais pu me dire que tu venais !": "Могла бы сказать, что придёшь!",
    "J’aurais dû prendre le train.": "Надо было ехать поездом.",
    "Elle serait venue, mais elle était malade.": "Она бы пришла, но болела.",
    "Nous aurions aimé vous voir.": "Нам бы хотелось с вами увидеться.",
    "Vous n’auriez pas dû partir si tôt.": "Вам не стоило уходить так рано.",
    "Avec une voiture, ils seraient partis plus tôt.": "На машине они бы выехали раньше.",
    "Selon les témoins, l’homme aurait tiré deux fois.": "По словам свидетелей, мужчина якобы выстрелил дважды.",
    "Je n’ai rien dit.": "Я ничего не сказала.",
    "Il m’a dit qu’il partirait le lendemain.": "Он сказал мне, что уедет на следующий день.",
    "Quand je suis arrivée, elle avait déjà mangé.": "Когда я пришла, она уже поела.",
    "J’aurais dû partir plus tôt.": "Надо было выйти раньше.",
    "Tu aurais pu me prévenir !": "Могла бы и предупредить!",
    "Elle serait venue avec plaisir.": "Она бы с удовольствием пришла.",
    "Si j’avais de l’argent, j’achèterais une voiture.": "Если бы у меня были деньги, я бы купила машину.",
    "Il m’a dit qu’il était fatigué.": "Он сказал мне, что устал.",
    "Si j’avais su, je serais venue.": "Если бы я знала, я бы пришла.",
    "Si tu m’avais écoutée, tu n’aurais pas eu ce problème.": "Если бы ты меня послушала, у тебя не было бы этой проблемы.",
    "Si nous étions partis plus tôt, nous n’aurions pas raté le train.": "Если бы мы вышли раньше, мы бы не опоздали на поезд.",
    "Si elle avait eu le temps, elle serait venue.": "Если бы у неё было время, она бы пришла.",
    "S’il avait fait beau, nous serions allés à la plage.": "Если бы была хорошая погода, мы бы поехали на пляж.",
    "Si j’avais gagné au loto, j’aurais acheté une maison.": "Если бы я выиграла в лотерею, я бы купила дом.",
    "Si j’avais appris l’anglais, je le parlerais mieux aujourd’hui.": "Если бы я учила английский, сейчас говорила бы на нём лучше.",
    "Si j’avais su, je serais restée.": "Если бы я знала, я бы осталась.",
    "Si tu me l’avais demandé, je t’aurais aidée.": "Если бы ты меня попросила, я бы тебе помогла.",
    "Si l’entreprise avait investi plus tôt, elle aurait moins de difficultés aujourd’hui.": "Если бы компания вложилась раньше, сейчас у неё было бы меньше трудностей.",
    "Si tu étais partie plus tôt, tu n’aurais pas raté le bus.": "Если бы ты вышла раньше, ты бы не опоздала на автобус.",
    "Si elle avait eu le temps, elle t’aurait aidé.": "Если бы у неё было время, она бы тебе помогла.",
    "Si j’avais étudié, j’aurais réussi l’examen.": "Если бы я занималась, я бы сдала экзамен.",
    "Si j’avais appris le piano, j’en jouerais aujourd’hui.": "Если бы я научилась играть на пианино, сейчас бы играла.",
    "Selon la radio, le président serait malade.": "По сообщению радио, президент болен.",
    "C’est exactement ce que je pensais.": "Именно так я и думала.",
    "Si tu étais partie plus tôt, tu ne l’aurais pas raté.": "Если бы ты вышла раньше, ты бы на него не опоздала.",
    "Si j’avais appris à nager, j’irais à la mer aujourd’hui.": "Если бы я научилась плавать, сейчас ездила бы на море.",
    "Celle qui a gagné est ma sœur.": "Та, кто выиграла, — моя сестра.",
    "Il pleut. Pourtant, nous sortons.": "Идёт дождь. И всё же мы выходим.",
    "Malgré la pluie, le match a eu lieu.": "Несмотря на дождь, матч состоялся.",
    "Je l’aime bien, même s’il est un peu bizarre.": "Он мне нравится, хотя он немного странный.",
    "Elle travaille beaucoup, alors que son frère ne fait rien.": "Она много работает, тогда как её брат ничего не делает.",
    "Au lieu de regarder la télé, lis un livre !": "Вместо того чтобы смотреть телевизор, почитай книгу!",
    "Même si tu ne veux pas, tu dois venir.": "Даже если не хочешь, ты должна прийти.",
    "Malgré la fatigue, elle a continué.": "Несмотря на усталость, она продолжала.",
    "Bien que ce soit difficile, je continue.": "Хотя это трудно, я продолжаю.",
    "Malgré le froid, nous sommes sortis.": "Несмотря на холод, мы вышли на улицу.",
    "Il travaille alors que je me repose.": "Он работает, а я отдыхаю.",
    "Malgré ses efforts, il n’a pas obtenu le poste.": "Несмотря на все старания, он не получил эту должность.",
    "Malgré la neige, les trains roulent.": "Несмотря на снег, поезда ходят.",
    "Il est riche ; pourtant, il n’est pas heureux.": "Он богат, и всё же он несчастлив.",
    "Même s’il fait froid, je vais nager.": "Даже когда холодно, я хожу плавать.",
    "Elle parle trois langues alors que son frère n’en parle qu’une.": "Она говорит на трёх языках, тогда как её брат — только на одном.",
    "Au lieu de te plaindre, aide-moi !": "Вместо того чтобы жаловаться, помоги мне!",
    "Bien que ce soit cher, je l’achète.": "Хотя это дорого, я это покупаю.",
    "J’aurais dû t’écouter.": "Надо было тебя послушать.",
    "Ceux qui veulent partir peuvent partir.": "Кто хочет уйти, может идти.",
    "Je n’ai vu personne hier soir.": "Вчера вечером я никого не видела.",
    "Malgré la pluie, nous sommes sortis.": "Несмотря на дождь, мы вышли на улицу.",
    "Il est riche. Pourtant, il n’est pas heureux.": "Он богат. И всё же он несчастлив.",
    "Même si tu ne veux pas, viens.": "Даже если не хочешь, приходи.",
    "Elle travaille alors que moi, je dors.": "Она работает, а я сплю.",
    "Si tu m’avais appelée, je serais venue.": "Если бы ты мне позвонила, я бы пришла.",
    "Je regrette d’être parti si vite.": "Жалею, что уехал так быстро.",
    "Elle regrette de ne pas avoir appris l’espagnol.": "Она жалеет, что не выучила испанский.",
    "Après avoir mangé, nous sommes sortis.": "Поев, мы вышли на улицу.",
    "Je ne regrette pas d’être venue.": "Я не жалею, что пришла.",
    "Si seulement j’avais su !": "Если бы я только знала!",
    "Si tu étais venue, tu aurais rencontré mes amis.": "Если бы ты пришла, ты бы познакомилась с моими друзьями.",
    "Si j’avais accepté ce poste, je vivrais à New York aujourd’hui.": "Если бы я согласился на эту работу, сейчас жил бы в Нью-Йорке.",
    "Je regrette de ne pas être venue.": "Жалею, что не пришла.",
    "Il ne regrette pas d’avoir refusé ce poste.": "Он не жалеет, что отказался от этой должности.",
    "Si nous avions réservé, nous aurions une table maintenant.": "Если бы мы забронировали, у нас сейчас был бы столик.",
    "Je regrette d’avoir dit ça.": "Жалею, что это сказала.",
    "Après être arrivée, elle a appelé sa mère.": "Приехав, она позвонила маме.",
    "Si seulement tu étais là !": "Если бы ты только была здесь!",
    "Si j’avais pris le train, je serais déjà arrivée.": "Если бы я поехала поездом, я бы уже была на месте.",
    "Si tu avais travaillé, tu aurais réussi ton examen.": "Если бы ты занималась, ты бы сдала экзамен.",
    "Si j’avais de l’argent, je ferais le tour du monde.": "Если бы у меня были деньги, я бы объехала весь мир.",
    "Malgré la pluie, il est venu.": "Несмотря на дождь, он пришёл.",
    "Même s’il pleut, je sortirai.": "Даже если будет дождь, я выйду.",
    "Elle aurait dû partir plus tôt.": "Ей надо было выйти раньше.",
    "Personne n’a appelé ce matin.": "Сегодня утром никто не звонил.",
    "Si j’avais pris le bus, je serais arrivée à l’heure.": "Если бы я поехала на автобусе, я бы приехала вовремя.",
    "Au lieu de dormir, travaille !": "Вместо того чтобы спать, работай!",
    "Même s’il pleut, je viendrai.": "Даже если будет дождь, я приду.",
    "Si j’avais su, je ne serais pas venue.": "Если бы я знала, я бы не пришла.",
    "Si j’avais appris le russe enfant, je le parlerais mieux aujourd’hui.": "Если бы я учила русский в детстве, сейчас говорила бы на нём лучше.",
    "Malgré la neige, l’avion a décollé.": "Несмотря на снег, самолёт взлетел.",
    "Il pleut ; pourtant, je vais courir.": "Идёт дождь, и всё же я иду на пробежку.",
    "Elle dort alors que moi, je travaille.": "Она спит, а я работаю.",
    "Même si tu as raison, tu dois t’excuser.": "Даже если ты права, ты должна извиниться.",
    "Si j’avais su, je serais partie plus tôt.": "Если бы я знала, я бы уехала раньше.",
    "Au lieu de te plaindre, agis.": "Вместо того чтобы жаловаться, действуй.",
    "Si tu m’avais écoutée, tu aurais eu moins de problèmes.": "Если бы ты меня послушала, у тебя было бы меньше проблем.",
    "S’il avait fait beau, nous serions sortis.": "Если бы была хорошая погода, мы бы вышли погулять.",
    "J’aurais aimé te voir.": "Мне бы хотелось тебя увидеть.",
    "Malgré ses efforts, elle a échoué.": "Несмотря на все старания, она не справилась.",
    "Bien qu’il soit tard, je reste.": "Хотя уже поздно, я остаюсь.",
    "Je regrette d’avoir menti.": "Жалею, что соврала.",
    "Elle a dit qu’elle avait déjà mangé.": "Она сказала, что уже поела.",
    "Je ne connais personne ici.": "Я здесь никого не знаю.",
    "Ceux qui ont fini peuvent sortir.": "Кто закончил, может выйти.",
}
