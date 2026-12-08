# -*- coding: utf-8 -*-
"""Ноябрь, неделя 2: юнит 2 « Changer de vie » (16–21.11).

План: french-plans/noyabr-2026-plan.md. Тексты Софии и Тома и диалог по телефону написаны для уроков,
видео подобраны и проверены 08.12.2026. Идентификаторы — ключи прогресса: только дописывать в конец.
"""
from units_common import (LETTERS, W, FUT, COND, VF, P, Q, video, lesson_steps, listen, msc, tcf_day_steps,  # noqa: F401
                          final_steps, sunday, PETIT_PRINCE, C, L, G, J, O, D, T, M, th, topic)

UNIT = {
    "id": 2, "name": "Changer de vie",
    "situation": "Планы и гипотезы: жильё, работа и быт после переезда.",
    "can": [
        "рассказать о планах на первые месяцы после переезда (futur simple)",
        "вежливо попросить и задать вопрос по объявлению (conditionnel)",
        "поставить условие: реальное (si + présent) и воображаемое (si + imparfait)",
        "говорить о еде и быте с en и y",
        "написать сообщение будущим соседям на 60–120 слов — письменное задание 1 формата TCF",
    ],
    "task": "Vous allez vivre dans une colocation en France. Vous écrivez un message à vos futurs colocataires : vous vous présentez, "
            "vous parlez de vos projets et de vos habitudes, et vous posez vos questions. (60–120 mots)",
    "min": 60, "max": 120, "tcf": 1, "level": "A2+, цель — B1",
    "grammar": "futur simple, conditionnel présent (вежливость, желание, совет), si + présent / futur и si + imparfait / conditionnel, партитивы, en и y",
    "parts": [
        {"n": 1, "fr": "Qui je suis", "ru": "кто ты, откуда, чем занимаешься"},
        {"n": 2, "fr": "Mes projets", "ru": "что будешь делать в первые месяцы (futur)"},
        {"n": 3, "fr": "Ce que j’aimerais", "ru": "пожелания и вежливые вопросы (conditionnel)"},
        {"n": 4, "fr": "Si…", "ru": "условия: если…, то…"},
        {"n": 5, "fr": "La vie ensemble", "ru": "быт: еда, привычки, en и y"},
    ],
}

DAYS = [sunday("2026-11-15")]

# ================================================================ 16.11 · урок 2.1 · futur simple
DAYS.append({
    "date": "2026-11-16", "type": "учебный", "unit": 2, "lesson": "2.1", "minutes": 210, "unitStart": True,
    "topic": "Futur simple: планы после переезда",
    "steps": lesson_steps(
        listening={"items": listen("Xj-J-4Vpb1Y", "Where Do You See Yourself in 5 Years? | Easy French 232", "Easy French", "8:24",
                                   "1. Первый просмотр с французскими субтитрами: для 3 человек запиши одним-двумя словами, где они видят себя через 5 лет. "
                                   "2. Второй просмотр: выпиши 4 формы будущего — futur simple (je serai) или futur proche (je vais être). "
                                   "3. По желанию: ответь вслух на тот же вопрос тремя фразами в futur simple.")},
        course=msc(1, 1, "Курс A2 закончился на юните 1, дальше идём по курсу B1 по порядку.")),
    "warmup": [
        G("Avant, j’___ à Moscou.", "habiter · imparfait", "habitais"),
        G("Soudain, le téléphone ___ .", "sonner · passé composé", "a sonné"),
        G("Les clés ? Je les ai ___ .", "trouver + согласование", "trouvées"),
        G("J’apprends le français ___ septembre.", "с сентября", "depuis"),
        G("Je suis arrivée ___ deux mois.", "два месяца назад", "il y a"),
    ],
    "doc": {
        "title": "Dans trois semaines, je pars !",
        "who": "Пост Софии, итальянки, которая переезжает из Милана в Бордо. Текст написан для урока, почти все глаголы — в futur simple.",
        "pre": C("Заголовок: « Dans trois semaines, je pars ! ». О чём будет текст?", ["о планах после переезда", "о воспоминаниях детства", "о жалобе на соседей", "о прошлом отпуске"]),
        "listen": "Шаг 1. Послушай текст без букв и ответь на вопросы TCF. Шаг 2. Открой текст, послушай ещё раз и проверь себя.",
        "text": "Dans trois semaines, je quitterai Milan et je partirai à Bordeaux. Au début, j’habiterai chez une amie, puis je chercherai une colocation "
                "près du centre. Je commencerai mon nouveau travail le premier mars : je serai graphiste dans une petite agence. Le matin, j’irai au bureau "
                "à vélo, parce que la ville est plate. Le soir, je prendrai des cours de français : dans un an, je veux parler sans accent ! "
                "Le week-end, nous visiterons la région avec mon copain, qui viendra en avril. Nous ferons du surf à Lacanau et nous goûterons les vins "
                "de la région… pas tous, bien sûr ! Ce sera difficile au début, je le sais. Mais je n’aurai pas peur : je saurai m’adapter.",
        "ru": "Через три недели я уеду из Милана в Бордо. Сначала поживу у подруги, потом поищу квартиру с соседями поближе к центру. Новую работу начну "
              "первого марта: буду графическим дизайнером в небольшом агентстве. Утром буду ездить в офис на велосипеде, потому что город ровный. "
              "Вечером буду ходить на курсы французского: через год хочу говорить без акцента! По выходным будем ездить по региону с моим парнем, "
              "который приедет в апреле. Будем серфить в Лакано и пробовать местные вина… не все, конечно! Сначала будет трудно, я знаю. "
              "Но я не буду бояться: я сумею привыкнуть.",
        "quiz": [
            Q("Où Sofia habitera-t-elle au début ?", ["chez une amie", "dans une colocation", "à l’hôtel", "chez son copain"]),
            Q("Quel sera son travail ?", ["graphiste", "professeure de français", "serveuse", "guide touristique"]),
            Q("Comment ira-t-elle au bureau ?", ["à vélo", "en tram", "à pied", "en voiture"]),
            VF("Son copain arrivera en même temps qu’elle.", 1),
            VF("Elle prendra des cours de français le soir.", 0),
            VF("Sofia a déjà visité Bordeaux.", 2),
        ],
        "hunt": {"q": "Охота на формы: нажми на все глаголы в futur simple. Их 15.",
                 "forms": ["quitterai", "partirai", "habiterai", "chercherai", "commencerai", "serai", "irai", "prendrai", "visiterons",
                           "viendra", "ferons", "goûterons", "sera", "aurai", "saurai"]},
        "chunks": [["dans trois semaines", "через три недели"], ["au début", "сначала, поначалу"], ["chercher une colocation", "искать квартиру с соседями"],
                   ["près du centre", "рядом с центром"], ["aller au bureau à vélo", "ездить в офис на велосипеде"], ["parler sans accent", "говорить без акцента"],
                   ["ce sera difficile au début", "сначала будет трудно"], ["je saurai m’adapter", "я сумею привыкнуть"]],
    },
    "observe": {
        "intro": "Формы из текста Софии:",
        "table": [["правильные: инфинитив + окончание", "je quitter-ai, je partir-ai, je chercher-ai, nous visiter-ons, je prendr-ai"],
                  ["неправильные: другая основа", "être → je serai, ce sera · aller → j’irai · avoir → j’aurai · venir → il viendra · faire → nous ferons · savoir → je saurai"]],
        "qs": [G("je partir___", "Какое окончание у je?", "ai"), C("« J’irai » — это будущее от…", ["aller", "avoir", "être", "dire"])],
        "rule": "Как образуется futur simple у правильных глаголов? Ответь одной строкой.",
        "model": "Инфинитив + окончания -ai, -as, -a, -ons, -ez, -ont (почти présent от avoir). У глаголов на -re исчезает e: prendre → je prendrai. "
                 "Неправильные глаголы меняют основу, окончания те же: serai, aurai, irai, ferai, viendrai, saurai, pourrai, voudrai, devrai.",
    },
    "theory": [
        th("Форма", "Инфинитив + -ai, -as, -a, -ons, -ez, -ont. У глаголов на -re e исчезает.",
           table=[["parler → je parlerai", "я буду говорить / скажу"], ["finir → tu finiras", "ты закончишь"], ["prendre → il prendra", "он возьмёт"],
                  ["acheter → nous achèterons", "мы купим: è, как в présent"], ["appeler → vous appellerez", "вы позвоните: ll"]]),
        th("Неправильные основы", "Окончания те же, меняется основа. Их стоит выучить списком.",
           table=[["être → je serai", "я буду"], ["avoir → j’aurai", "у меня будет"], ["aller → j’irai", "я пойду, поеду"], ["faire → je ferai", "я сделаю"],
                  ["venir → je viendrai", "я приду"], ["pouvoir → je pourrai", "я смогу"], ["vouloir → je voudrai", "я захочу"], ["devoir → je devrai", "я должна буду"],
                  ["savoir → je saurai", "я буду знать, сумею"], ["voir → je verrai", "я увижу"], ["il faut → il faudra", "нужно будет"]]),
        th("Futur proche или futur simple", "Futur proche (je vais partir) — скоро и уже решено. Futur simple (je partirai) — планы, обещания, прогнозы, письменная речь. В письмах и в TCF чаще futur simple.",
           exs=[["Attention, tu vas tomber !", "Осторожно, упадёшь! (сейчас)"], ["Un jour, je parlerai sans accent.", "Когда-нибудь я буду говорить без акцента."]]),
        th("Quand + futur", "Когда речь о будущем, после quand тоже futur — как в русском «когда приеду».",
           exs=[["Quand j’arriverai, je t’appellerai.", "Когда приеду, позвоню тебе."]]),
    ],
    "topics": [topic("t-futur", "Futur simple",
                     ("être → je …", ["serai", "serais", "étais"]),
                     ("aller → nous …", ["irons", "allerons", "irions"]),
                     ("Quand j’… à Lyon, je t’appellerai.", ["arriverai", "arrive", "arrivais"]))],
    "exercises": [
        C("aller → j’___", ["irai", "allerai", "irais"]),
        J("être (futur simple)", [["je", "serai"], ["tu", "seras"], ["il", "sera"], ["nous", "serons"], ["vous", "serez"], ["ils", "seront"]], q="être в futur simple: «я буду…»"),
        G("Demain, j’___ mes parents.", "appeler", "appellerai"),
        G("L’année prochaine, nous ___ en France.", "vivre", "vivrons"),
        G("Tu ___ le temps ce soir ?", "avoir", "auras"),
        G("Ils ___ samedi en train.", "venir", "viendront"),
        G("Quand tu ___ à Bordeaux, appelle-moi !", "arriver · quand + futur", "arriveras"),
        L("Je parlerai avec le propriétaire.", ["je parle", "je parlerai", "je parlerais"], 1),
        L("Nous ferons les courses.", ["nous faisons", "nous ferons", "nous ferions"], 1),
        T("Через месяц я буду жить во Франции.", "Dans un mois, je vivrai en France.", "Dans un mois, j’habiterai en France.", "Je vivrai en France dans un mois.",
          "J’habiterai en France dans un mois."),
        T("Я тебе позвоню, когда приеду.", "Je t’appellerai quand j’arriverai.", "Quand j’arriverai, je t’appellerai."),
        O("Собери: «Мы увидим, что будет»", ["Nous", "verrons", "ce qui", "se passera"], "Nous verrons ce qui se passera."),
        Q("TCF · L’année prochaine, il y ___ plus de touristes à Bordeaux.", ["aura", "avait", "a eu", "aurait"]),
        P(1, "Представься одной фразой: кто ты и откуда.", "Je m’appelle …, j’ai … ans et je viens de …", r"\b(viens|suis|ai|habite)\b",
          "фраза в présent: je viens de…, je suis…, j’ai…", pre="Bonjour à tous ! ", words=(5, 14)),
        P(2, "Что ты будешь делать в первую неделю? Два глагола в futur simple.", "je chercherai du travail et je visiterai la ville", FUT,
          "futur simple: -rai, -ras, -ra…", pre="La première semaine, ", words=(5, 12)),
        P(2, "Что ты будешь делать, когда хорошо заговоришь по-французски?", "je parlerai avec tous mes voisins", FUT, "futur simple во второй части",
          pre="Quand je parlerai bien français, ", words=(3, 10)),
    ],
    "sprint": [
        Q("Demain, il ___ beau.", ["fera", "faira", "faisait", "a fait"]),
        Q("Nous ___ à Lyon la semaine prochaine.", ["serons", "serions", "étions", "avons été"]),
        Q("Quand tu ___ grande, tu comprendras.", ["seras", "serais", "étais", "as été"]),
        Q("Je ne ___ pas venir lundi prochain.", ["pourrai", "pouvrai", "pouvais", "ai pu"]),
        Q("Demain, ils ___ le train de 8 heures.", ["prendront", "prenderont", "prenaient", "ont pris"]),
        Q("Vous ___ demain à quelle heure ?", ["viendrez", "venirez", "veniez", "êtes venus"]),
        Q("L’été prochain, j’___ en Bretagne.", ["irai", "allerai", "allais", "suis allée"]),
        Q("Quand j’étais petite, nous ___ souvent à la mer.", ["allions", "irons", "allons", "irions"]),
        Q("Ta valise ? Je l’ai ___ hier soir.", ["faite", "fait", "faits", "faire"]),
        Q("J’habite à Lyon ___ deux ans.", ["depuis", "il y a", "pendant", "dans"]),
    ],
    "wtext": {
        "intro": "Новый юнит — новый текст: сообщение будущим соседям по квартире. В декабре и в этом юните куски — уже целые фразы. Сегодня заполняются части 1 и 2.",
        "micro": [P(1, "Микрозадание: чем ты занимаешься? Одна фраза о работе или учёбе.", "Je suis développeuse et j’apprends le français",
                    r"\b(suis|travaille|étudie|apprends)\b", "je suis… / je travaille… / j’étudie…", words=(4, 12))],
    },
    "wrap": {"task": "Доделай недоделанное или ещё раз послушай текст Софии и повтори его вслух за озвучкой.",
             "can": ["образовать futur simple от инфинитива", "назвать 10 неправильных основ: serai, aurai, irai, ferai…", "рассказать о планах на первую неделю после переезда"]},
})

# ================================================================ 17.11 · урок 2.2 · conditionnel présent
DAYS.append({
    "date": "2026-11-17", "type": "учебный", "unit": 2, "lesson": "2.2", "minutes": 210,
    "topic": "Conditionnel: вежливость, желание, совет",
    "steps": lesson_steps(
        listening={"items": listen("t-avin9iHrI", "Rent: How Much Do Parisians Pay To Live in Paris? | Easy French 127", "Easy French", "8:35",
                                   "1. Первый просмотр: для 3 человек запиши, сколько они платят и сколько у них квадратных метров. "
                                   "2. Второй просмотр: выпиши 3 слова о жилье (loyer, charges…) — они пригодятся в тексте недели. "
                                   "3. По желанию: скажи вслух, какую квартиру ты хотела бы, тремя фразами с j’aimerais / je voudrais.")},
        course=msc(1, 2)),
    "warmup": [
        G("Demain, j’___ à la banque.", "aller · futur simple", "irai"),
        G("Nous ___ le temps ce week-end.", "avoir · futur simple", "aurons"),
        G("Quand tu ___, appelle-moi.", "arriver · quand + futur", "arriveras"),
        G("Il ___ beau demain.", "faire · futur simple", "fera"),
        G("Avant, nous ___ près de la gare.", "habiter · imparfait", "habitions"),
    ],
    "doc": {
        "title": "Chambre à louer",
        "who": "Объявление о комнате в Бордо и ответ Софии. Тексты написаны для урока: в письме почти все просьбы — в conditionnel.",
        "pre": C("Объявление « Chambre à louer » и письмо в ответ. Чего ждать от письма?", ["вежливых вопросов о комнате", "жалобы на шум", "рассказа о детстве", "рецепта"]),
        "listen": "Шаг 1. Послушай объявление и письмо без букв и ответь на вопросы. Шаг 2. Открой текст и найди все вежливые формы.",
        "text": "Colocation à Bordeaux, quartier Saint-Michel. Grande chambre meublée dans un appartement de 90 m², 450 € par mois, charges comprises. "
                "Nous sommes trois, Paul, Inès et Karim, nous avons entre 25 et 30 ans et nous travaillons tous. Nous cherchons une personne calme et sympa. "
                "Bonjour, je m’appelle Sofia, j’ai 28 ans et je suis graphiste. Votre annonce m’intéresse beaucoup. Je voudrais savoir si la chambre est encore libre. "
                "Pourriez-vous me dire quand je pourrais la visiter ? Je serais disponible samedi matin. J’aurais aussi deux questions : est-ce qu’il y a une machine "
                "à laver ? Et est-ce que ce serait possible de garder un vélo dans l’appartement ? Je préférerais ne pas le laisser dans la rue. "
                "Merci beaucoup, j’aimerais bien vous rencontrer ! Sofia",
        "ru": "Квартира с соседями в Бордо, район Сен-Мишель. Большая меблированная комната в квартире 90 м², 450 € в месяц, коммунальные включены. "
              "Нас трое — Поль, Инес и Карим, нам от 25 до 30 лет, мы все работаем. Ищем спокойного и приятного человека. "
              "Здравствуйте, меня зовут София, мне 28 лет, я графический дизайнер. Ваше объявление меня очень заинтересовало. Я хотела бы узнать, свободна ли ещё комната. "
              "Не могли бы вы сказать, когда я могла бы её посмотреть? Я была бы свободна в субботу утром. У меня было бы ещё два вопроса: есть ли стиральная машина? "
              "И можно ли было бы держать велосипед в квартире? Я бы предпочла не оставлять его на улице. Большое спасибо, я была бы рада с вами познакомиться! София",
        "quiz": [
            Q("Combien coûte la chambre ?", ["450 € par mois, charges comprises", "450 € sans les charges", "90 € par semaine", "350 € par mois"]),
            Q("Qui habite déjà dans l’appartement ?", ["trois personnes qui travaillent", "trois étudiants", "une famille", "un couple"]),
            Q("Pourquoi Sofia écrit-elle ?", ["pour visiter la chambre et poser des questions", "pour annuler une visite", "pour se plaindre du bruit", "pour vendre son vélo"]),
            VF("Sofia est disponible samedi matin.", 0),
            VF("Il y a une machine à laver dans l’appartement.", 2),
            VF("Sofia veut laisser son vélo dans la rue.", 1),
        ],
        "hunt": {"q": "Охота на формы: нажми на все глаголы в conditionnel (окончания -ais, -ait, -iez). Их 8.",
                 "forms": ["voudrais", "pourriez", "pourrais", "serais", "aurais", "serait", "préférerais", "aimerais"]},
        "chunks": [["une chambre meublée", "меблированная комната"], ["charges comprises", "коммунальные включены"], ["votre annonce m’intéresse", "ваше объявление меня интересует"],
                   ["je voudrais savoir si…", "я хотела бы узнать, …ли"], ["pourriez-vous me dire…", "не могли бы вы сказать…"], ["je serais disponible", "я была бы свободна"],
                   ["est-ce que ce serait possible de…", "можно ли было бы…"], ["j’aimerais bien vous rencontrer", "я была бы рада с вами познакомиться"]],
    },
    "observe": {
        "intro": "Как Софии удаётся звучать вежливо:",
        "table": [["je veux savoir → je voudrais savoir", "просьба мягче"], ["pouvez-vous ? → pourriez-vous ?", "вопрос мягче"],
                  ["c’est possible ? → ce serait possible ?", "вопрос мягче"], ["j’aime → j’aimerais", "желание"]],
        "qs": [C("« Je voudrais » собрано из…", ["основы futur (voudr-) + окончания imparfait (-ais)", "imparfait: je voulais", "présent: je veux"]),
               G("je pourr___", "окончание je, как в imparfait", "ais")],
        "rule": "Из каких двух частей собран conditionnel и зачем он в письме? Ответь одной строкой.",
        "model": "Основа futur simple (voudr-, pourr-, ser-, aur-, aimer-) + окончания imparfait (-ais, -ais, -ait, -ions, -iez, -aient). "
                 "Он смягчает просьбу, выражает желание и даёт совет.",
    },
    "theory": [
        th("Форма", "Основа futur + окончания imparfait.",
           table=[["aimer → j’aimerais", "я бы хотела"], ["pouvoir → vous pourriez", "вы могли бы"], ["être → ce serait", "это было бы"],
                  ["avoir → nous aurions", "у нас было бы"], ["vouloir → ils voudraient", "они хотели бы"], ["devoir → tu devrais", "тебе следовало бы"]]),
        th("Вежливость", "Просьба в conditionnel звучит мягче — в письме хозяину или в агентство это норма.",
           exs=[["Je voudrais visiter l’appartement.", "Я хотела бы посмотреть квартиру."], ["Pourriez-vous m’envoyer des photos ?", "Не могли бы вы прислать фото?"],
                ["Est-ce que ce serait possible de visiter samedi ?", "Можно ли было бы посмотреть в субботу?"]]),
        th("Желание и совет", "J’aimerais / je voudrais + инфинитив — мечта. Tu devrais / vous pourriez — совет.",
           exs=[["J’aimerais habiter près de la mer.", "Я бы хотела жить у моря."], ["Tu devrais chercher dans un autre quartier.", "Тебе стоило бы искать в другом районе."]]),
        th("Ловушка на письме", "Je voudrai (futur) и je voudrais (conditionnel) звучат почти одинаково. -ai — «буду», -ais — «бы». В просьбах всегда -ais."),
    ],
    "topics": [topic("t-cond", "Conditionnel présent",
                     ("pouvoir → vous …", ["pourriez", "pouviez", "pourrez"]),
                     ("Je … visiter la chambre. (вежливо)", ["voudrais", "voudrai", "veux bien"]),
                     ("Tu … te reposer. (совет)", ["devrais", "devras", "dois"]))],
    "exercises": [
        C("vouloir → je ___ (вежливо)", ["voudrais", "voudrai", "voulais"]),
        J("pouvoir (conditionnel)", [["je", "pourrais"], ["tu", "pourrais"], ["il", "pourrait"], ["nous", "pourrions"], ["vous", "pourriez"], ["ils", "pourraient"]],
          q="pouvoir в conditionnel: «я могла бы…»"),
        G("___-vous m’aider, s’il vous plaît ?", "pouvoir · вежливо", "Pourriez"),
        G("J’___ habiter au centre-ville.", "aimer · желание", "aimerais"),
        G("Tu ___ visiter l’appartement avant de signer.", "devoir · совет", "devrais"),
        G("Ce ___ possible de visiter samedi ?", "être · вежливо", "serait"),
        G("Nous ___ besoin d’une chambre meublée.", "avoir · вежливо", "aurions"),
        L("Je voudrais une chambre calme.", ["je veux", "je voudrais", "je voulais"], 1),
        L("Vous pourriez fermer la fenêtre ?", ["vous pouvez", "vous pourriez", "vous pouviez"], 1),
        T("Не могли бы вы прислать мне фото квартиры?", "Pourriez-vous m’envoyer des photos de l’appartement ?", "Vous pourriez m’envoyer des photos de l’appartement ?",
          "Pourriez-vous m’envoyer les photos de l’appartement ?"),
        T("Я бы хотела жить рядом с работой.", "J’aimerais habiter près de mon travail.", "Je voudrais habiter près de mon travail.", "J’aimerais vivre près de mon travail.",
          "Je voudrais vivre près de mon travail.", "J’aimerais habiter près du travail.", "Je voudrais habiter près du travail."),
        O("Собери: «Тебе стоило бы позвонить хозяину»", ["Tu", "devrais", "appeler", "le propriétaire"], "Tu devrais appeler le propriétaire."),
        Q("TCF · Excusez-moi, vous ___ l’heure, s’il vous plaît ?", ["auriez", "aurez", "aviez", "auraient"]),
        P(3, "Первая вежливая просьба к будущим соседям (целая фраза).", "Je voudrais savoir si la chambre est encore libre.",
          r"\b(voudrais|aimerais|pourriez|pourrais|serait|préférerais)\b", "conditionnel: voudrais, aimerais, pourriez…", words=(5, 14)),
        P(3, "Вторая просьба: что ты хочешь узнать или получить?", "m’envoyer des photos de la chambre", r"^(m'|me |nous |)" + W + r"(er|ir|re)\b",
          "инфинитив после pourriez-vous", pre="Pourriez-vous ", words=(3, 10)),
    ],
    "sprint": [
        Q("Je ___ un café, s’il vous plaît.", ["voudrais", "voudrai", "voulais", "voudrions"]),
        Q("Vous ___ m’aider ?", ["pourriez", "pouvoirez", "pouviez", "pourrions"]),
        Q("À ta place, je ___ un appartement plus petit.", ["chercherais", "chercherai", "cherchais", "cherche"]),
        Q("Ce ___ génial de vivre au bord de la mer, mais c’est trop cher.", ["serait", "sera", "était", "soit"]),
        Q("Tu as l’air fatiguée : tu ___ te coucher plus tôt.", ["devrais", "devrait", "devriez", "devrions"]),
        Q("Il ___ visiter la chambre samedi, si c’est possible.", ["aimerait", "aimerais", "aimeraient", "aimerai"]),
        Q("Vous ___ une chambre libre pour ce soir ?", ["auriez", "auraient", "aurions", "aurais"]),
        Q("Demain, nous ___ chez le propriétaire.", ["irons", "irions", "allions", "allerons"]),
        Q("Quand j’étais étudiante, je ___ dans une colocation.", ["vivais", "vivrais", "vivrai", "vis"]),
        Q("Les photos ? Je les ai ___ hier.", ["envoyées", "envoyé", "envoyés", "envoyée"]),
    ],
    "wtext": {
        "intro": "Сегодня в каркас добавилась часть 3: пожелания и вежливые вопросы.",
        "micro": [P(3, "Микрозадание: какой ты видишь свою комнату? J’aimerais / je préférerais + деталь (целая фраза).", "J’aimerais une chambre calme avec un bureau",
                    r"\b(aimerais|préférerais|voudrais)\b", "aimerais / préférerais / voudrais", words=(4, 12))],
    },
    "wrap": {"task": "Доделай недоделанное или перечитай письмо Софии вслух, как будто звонишь хозяину.",
             "can": ["образовать conditionnel: основа futur + -ais", "вежливо попросить: je voudrais…, pourriez-vous…", "дать совет: tu devrais…"]},
})

# ================================================================ 18.11 · урок 2.3 · si
DAYS.append({
    "date": "2026-11-18", "type": "учебный", "unit": 2, "lesson": "2.3", "minutes": 210,
    "topic": "Si: реальное и воображаемое условие",
    "steps": lesson_steps(
        listening={"items": listen("VidF6hKAiZo", "Slow French Conversation: Making Plans | Super Easy French 175", "Easy French", "5:50",
                                   "1. Посмотри 2 раза с французскими субтитрами: о чём договариваются собеседники? Ответь себе одной фразой. "
                                   "2. Выпиши все фразы с si или с будущим временем. "
                                   "3. Shadowing: повтори вслух 5 реплик вслед за говорящими, потом переделай 2 из них в «если бы…» (si + imparfait).")},
        course=msc(1, 3)),
    "warmup": [
        G("Je ___ savoir si la chambre est libre.", "vouloir · вежливо", "voudrais"),
        G("___-vous m’envoyer l’adresse ?", "pouvoir · вежливо", "Pourriez"),
        G("Tu ___ visiter avant de signer.", "devoir · совет", "devrais"),
        G("Demain, nous ___ la réponse.", "savoir · futur simple", "saurons"),
        G("Quand j’___ petite, j’adorais la neige.", "être · imparfait", "étais"),
    ],
    "doc": {
        "title": "Au téléphone avec Paul",
        "who": "София звонит Полю по объявлению. Диалог написан для урока: почти в каждой реплике есть si.",
        "pre": C("София звонит по объявлению. О чём, скорее всего, пойдёт речь?", ["о визите и условиях жизни", "о погоде в Милане", "о её детстве", "о футболе"]),
        "listen": "Шаг 1. Послушай диалог без букв и ответь на вопросы. Шаг 2. Открой текст и найди все si.",
        "text": "— Allô, Paul ? C’est Sofia, pour la chambre. — Ah oui, bonjour ! Si vous voulez, vous pouvez passer samedi à dix heures. "
                "— Parfait. Et si je prends la chambre, quand est-ce que je pourrai emménager ? — Si tout va bien, le premier mars. "
                "— Super. J’ai un vélo : si je le laisse dans la cour, ce sera un problème ? — Non, pas du tout. Mais si j’étais vous, je l’attacherais bien : "
                "il y a eu des vols l’année dernière. — D’accord. Et si on s’entend bien, on pourrait faire des dîners ensemble ? "
                "— Bien sûr ! Inès fait la cuisine tous les dimanches. Si vous aimez le couscous, vous serez contente ! "
                "— Si je pouvais, je viendrais demain ! — Ha ha, samedi, c’est déjà bien. À samedi !",
        "ru": "— Алло, Поль? Это София, насчёт комнаты. — А, да, здравствуйте! Если хотите, можете зайти в субботу в десять. "
              "— Отлично. А если я возьму комнату, когда я смогу въехать? — Если всё будет хорошо, первого марта. "
              "— Супер. У меня велосипед: если я оставлю его во дворе, это будет проблемой? — Нет, совсем нет. Но на вашем месте я бы его хорошо пристёгивал: "
              "в прошлом году были кражи. — Хорошо. А если мы поладим, можно было бы устраивать совместные ужины? "
              "— Конечно! Инес готовит каждое воскресенье. Если любите кускус, будете довольны! "
              "— Если бы могла, я бы пришла завтра! — Ха-ха, суббота — уже хорошо. До субботы!",
        "quiz": [
            Q("Quand Sofia peut-elle visiter la chambre ?", ["samedi à dix heures", "dimanche matin", "demain", "le premier mars"]),
            Q("Quand pourra-t-elle emménager, si tout va bien ?", ["le premier mars", "samedi", "dans un an", "fin avril"]),
            Q("Que conseille Paul pour le vélo ?", ["de bien l’attacher", "de le laisser dans la rue", "de le vendre", "de le monter dans la chambre"]),
            VF("Inès fait la cuisine tous les dimanches.", 0),
            VF("Il n’y a jamais eu de vols dans la cour.", 1),
            VF("Paul a un vélo, lui aussi.", 2),
        ],
        "hunt": {"q": "Охота на формы: нажми на глагол сразу после каждого si (он может быть склеен с s’). Их 8.",
                 "forms": ["voulez", "prends", "va", "laisse", "étais", "entend", "aimez", "pouvais"]},
        "chunks": [["si vous voulez", "если хотите"], ["passer samedi", "зайти в субботу"], ["emménager", "въехать, переехать в квартиру"],
                   ["si tout va bien", "если всё будет хорошо"], ["la cour", "двор"], ["si j’étais vous", "на вашем месте"],
                   ["si on s’entend bien", "если мы поладим"], ["si je pouvais", "если бы я могла"]],
    },
    "observe": {
        "intro": "Два вида условий в разговоре Софии и Поля:",
        "table": [["si vous voulez, vous pouvez passer", "si + présent → présent"], ["si tout va bien, … je pourrai / ce sera", "si + présent → futur: реально"],
                  ["si j’étais vous, je l’attacherais", "si + imparfait → conditionnel: воображаемое"], ["si je pouvais, je viendrais demain", "мечта, которой сейчас нет"]],
        "qs": [dict(C("« Si j’étais vous » — Поль на самом деле на месте Софии?", ["нет, это воображаемое", "да"]), fixed=True),
               G("Si tu viens, je ___ contente.", "être · реальное условие", "serai")],
        "rule": "Какое время стоит после si, когда условие реально, и когда оно воображаемое? Ответь одной строкой.",
        "model": "Реальное: si + présent, потом présent, futur или impératif. Воображаемое: si + imparfait, потом conditionnel. "
                 "Сразу после si никогда не бывает futur и conditionnel.",
    },
    "theory": [
        th("Реальное условие", "Si + présent, потом présent, futur или impératif.",
           table=[["Si tu veux, on y va.", "Если хочешь, пойдём."], ["S’il pleut, je prendrai le bus.", "Если будет дождь, поеду на автобусе."],
                  ["Si tu es libre, appelle-moi !", "Если свободна — позвони!"]]),
        th("Воображаемое условие", "Si + imparfait → conditionnel présent: сейчас этого нет — «если бы…».",
           table=[["Si j’avais de l’argent, j’achèterais un appartement.", "Если бы у меня были деньги, я купила бы квартиру."],
                  ["Si j’étais toi, je partirais.", "На твоём месте я бы уехала."]]),
        th("Главная ловушка", "После si не бывает futur и conditionnel, хотя по-русски «если будет», «если бы был».",
           exs=[["S’il fait beau demain… (не s’il fera)", "Если завтра будет хорошая погода…"], ["Si j’avais le temps… (не si j’aurais)", "Если бы у меня было время…"]]),
        th("Si + il → s’il", "Si сливается только с il и ils: s’il, s’ils. Si elle, si on — без слияния."),
    ],
    "topics": [topic("t-si", "Si: реальное и воображаемое",
                     ("S’il … demain, on restera à la maison.", ["pleut", "pleuvra", "pleuvrait"]),
                     ("Si j’avais le temps, je … plus.", ["lirais", "lirai", "lisais"]),
                     ("Si j’… riche, je voyagerais.", ["étais", "serais", "serai"]))],
    "exercises": [
        Q("Si tu ___, on peut dîner ensemble.", ["veux", "voudras", "voudrais", "voulu"]),
        Q("S’il ___ demain, je resterai chez moi.", ["pleut", "pleuvra", "pleuvrait", "a plu"]),
        G("Si j’___ plus de temps, je ferais du sport.", "avoir · воображаемое", "avais"),
        G("Si tu viens samedi, je te ___ la ville.", "montrer · реальное → futur", "montrerai"),
        G("Si nous habitions à Paris, nous ___ plus cher.", "payer · воображаемое", "paierions", "payerions"),
        G("Si vous ___ des questions, écrivez-moi.", "avoir · реальное", "avez"),
        G("Si j’étais toi, je ___ cette chambre.", "prendre · совет", "prendrais"),
        L("Si j’avais le temps, je viendrais.", ["si j’ai le temps, je viendrai", "si j’avais le temps, je viendrais", "si j’avais le temps, je venais"], 1),
        M("Соедини части фраз", [["Si tu as faim,", "il y a du fromage dans le frigo."], ["Si j’étais riche,", "j’achèterais une maison à Nice."],
                                 ["S’il fait beau demain,", "nous irons à la plage."], ["Si vous voulez visiter,", "appelez-moi."]]),
        T("Если бы я лучше говорила по-французски, я бы быстрее нашла работу.", "Si je parlais mieux français, je trouverais du travail plus vite.",
          "Si je parlais mieux le français, je trouverais du travail plus vite.", "Si je parlais mieux français, je trouverais un travail plus vite.",
          "Si je parlais mieux le français, je trouverais un travail plus vite.", "Si je parlais mieux français, je trouverais plus vite du travail.",
          "Si je parlais mieux le français, je trouverais plus vite du travail.", "Si je parlais mieux français, je trouverais plus vite un travail.",
          "Si je parlais mieux le français, je trouverais plus vite un travail."),
        T("Если хочешь, приходи в субботу.", "Si tu veux, viens samedi.", "Si tu veux, tu peux venir samedi."),
        O("Собери: «На твоём месте я бы подождала»", ["Si", "j’étais", "toi,", "j’attendrais"], "Si j’étais toi, j’attendrais."),
        Q("TCF · Je serais heureuse si vous ___ me répondre rapidement.", ["pouviez", "pourriez", "pourrez", "pouvez"]),
        P(4, "Реальное условие для соседей: si + présent, потом futur (целая фраза).", "Si vous avez besoin d’aide, je serai là",
          r"^si .*" + FUT, "si + présent, потом futur: …je serai / je ferai…", words=(6, 14)),
        P(4, "Воображаемое: если бы у тебя была квартира мечты… si + imparfait → conditionnel.", "Si j’avais un grand appartement, j’inviterais mes amis",
          r"^si .*\b" + W + r"ais\b.*" + COND, "si + imparfait (-ais), потом conditionnel (-rais)", words=(6, 14)),
    ],
    "sprint": [
        Q("Si tu ___, je t’attends.", ["veux", "voudras", "voudrais", "voulais"]),
        Q("S’il ___ beau, on ira au parc.", ["fait", "fera", "ferait", "faisait"]),
        Q("Si j’avais une voiture, je ___ en Bretagne.", ["partirais", "partirai", "pars", "partais"]),
        Q("Si nous ___ riches, nous voyagerions.", ["étions", "serions", "sommes", "serons"]),
        Q("Si vous ___ libres, venez dîner !", ["êtes", "serez", "seriez", "étiez"]),
        Q("Qu’est-ce que tu ___ si tu gagnais au loto ?", ["ferais", "feras", "fais", "faisais"]),
        Q("Si elle ___ le temps, elle t’appellera.", ["a", "aura", "aurait", "avait"]),
        Q("Pourriez-vous ___ dire où est la gare ?", ["me", "moi", "je", "m’"]),
        Q("L’année prochaine, il ___ 30 ans.", ["aura", "aurait", "avait", "a eu"]),
        Q("Hier, j’___ mes clés au bureau.", ["ai oublié", "oubliais", "oublierai", "oublierais"]),
    ],
    "wtext": {
        "intro": "Сегодня соединяем фразы прошлых дней и звоним по объявлению.",
        "show": [["2026-11-17", "e14"], ["2026-11-18", "e14"]],
        "micro": [P(4, "Микрозадание: соедини свою вчерашнюю просьбу и сегодняшнее условие в одну фразу связкой et / mais / alors / parce que.",
                    "Je voudrais visiter la chambre samedi, et si vous êtes d’accord, je viendrai à dix heures",
                    r"\b(et|mais|alors|donc|parce que)\b", "связка et / mais / alors / parce que", words=(8, 20))],
        "dialog": {"title": "Диалог с Claude: звонок по объявлению",
                   "note": "По желанию — голосом. Скопируй запрос, вставь в Claude и отвечай по одной фразе. Твоя цель — узнать 5 фактов.",
                   "prompt": "Давай разыграем телефонный разговор на французском (уровень A2+). Ты — Paul, ты сдаёшь комнату в квартире в Бордо, я звоню по объявлению. "
                             "Моя задача — узнать 5 фактов: цену и что в неё входит, дату, с которой можно въехать, когда можно прийти посмотреть, "
                             "правила квартиры (гости, шум, уборка) и есть ли рядом транспорт. Не говори эти факты сам, пока я не спрошу.\n"
                             "Правила: отвечай коротко и просто, используй futur simple, conditionnel и si. После каждой моей реплики сначала одной строкой по-русски "
                             "исправь мои ошибки (если их нет — напиши «без ошибок») и отметь, вежливо ли я спросила, потом ответь как Paul. "
                             "Когда я узнаю все 5 фактов или после 10 реплик, закончи разговор и дай мне по-русски 3 совета: что повторить. Начни: «Allô, oui ?»"},
    },
    "wrap": {"task": "Доделай недоделанное или перечитай диалог с Полем вслух по ролям.",
             "can": ["поставить реальное условие: si + présent → futur", "сказать «если бы»: si + imparfait → conditionnel", "не ставить futur и conditionnel сразу после si"]},
})

# ================================================================ 19.11 · урок 2.4 · партитивы, en, y
DAYS.append({
    "date": "2026-11-19", "type": "учебный", "unit": 2, "lesson": "2.4", "minutes": 210,
    "topic": "Du, de la, des · en и y",
    "steps": lesson_steps(
        listening={"items": listen("HADlVv4nZZQ", "Inside Hélène’s New Apartment – Slow French Conversation | Super Easy French 181", "Easy French", "11:47",
                                   "1. Первый просмотр с французскими субтитрами: запиши 5 комнат или предметов, которые показывает Hélène. "
                                   "2. Второй просмотр: выпиши 3 фразы с du / de la / des или с en и y. "
                                   "3. По желанию: опиши вслух свою квартиру пятью фразами (il y a…, j’y…, j’en ai…).")},
        course=msc(2, 1)),
    "warmup": [
        G("Si tu ___, on va au cinéma.", "vouloir · реальное", "veux"),
        G("Si j’avais le temps, je ___ plus.", "lire · воображаемое", "lirais"),
        G("S’il ___ demain, je prendrai le bus.", "pleuvoir · реальное", "pleut"),
        G("Nous ___ visiter samedi.", "aimer · conditionnel", "aimerions"),
        G("Ta valise ? Je l’ai ___ .", "faire + согласование", "faite"),
    ],
    "doc": {
        "title": "Message de Tom aux colocataires",
        "who": "Сообщение Тома из Монреаля будущим соседям. Это образец текста недели: те же 5 частей, что и в твоём каркасе. Написан для урока.",
        "pre": C("Это сообщение будущим соседям по квартире. Что в нём, скорее всего, будет?", ["рассказ о себе, планы и вопросы", "отказ от комнаты", "жалоба в агентство", "рецепт кускуса"]),
        "listen": "Шаг 1. Послушай без текста и ответь на вопросы. Шаг 2. Открой текст и найди 5 частей: кто я, планы, пожелания, условия, быт.",
        "text": "Bonjour à tous ! Je m’appelle Tom, j’ai 27 ans et je viens de Montréal. Dans deux semaines, je commencerai un stage à Bordeaux "
                "et j’aimerais beaucoup habiter avec vous. Je suis plutôt calme et je travaille beaucoup. Je fais du sport le matin : vous connaissez une salle "
                "près de chez vous ? Si oui, j’y irai trois fois par semaine. Je cuisine souvent : je fais des pâtes, du riz, de la soupe… et j’en prépare toujours trop, "
                "donc vous en mangerez aussi ! Je ne bois pas de café, mais je bois beaucoup de thé. Pour les courses, on pourrait faire une liste commune. "
                "Des questions ? N’hésitez pas à m’en poser ! À bientôt, Tom",
        "ru": "Всем привет! Меня зовут Том, мне 27 лет, я из Монреаля. Через две недели я начинаю стажировку в Бордо, и мне очень хотелось бы жить с вами. "
              "Я довольно спокойный и много работаю. По утрам я занимаюсь спортом: вы знаете спортзал рядом с вами? Если да, буду ходить туда три раза в неделю. "
              "Я часто готовлю: макароны, рис, суп… и всегда готовлю слишком много, так что вы тоже будете это есть! Я не пью кофе, зато пью много чая. "
              "Для покупок можно было бы завести общий список. Есть вопросы? Не стесняйтесь их задавать! До скорого, Том",
        "quiz": [
            Q("D’où vient Tom ?", ["de Montréal", "de Bordeaux", "de Bruxelles", "de Genève"]),
            Q("Pourquoi vient-il à Bordeaux ?", ["pour un stage", "pour ses études", "pour des vacances", "pour rejoindre sa copine"]),
            Q("Quelle boisson Tom ne boit-il pas ?", ["le café", "le thé", "l’eau", "le lait"]),
            VF("S’il y a une salle de sport, Tom y ira trois fois par semaine.", 0),
            VF("Tom propose de faire les courses tout seul.", 1),
            VF("Tom a déjà visité l’appartement.", 2),
        ],
        "hunt": {"q": "Охота на формы: нажми на все местоимения en и y (они бывают склеены с j’ и m’). Их 4.",
                 "forms": ["y", "en"]},
        "chunks": [["je suis plutôt calme", "я довольно спокойная"], ["faire du sport le matin", "заниматься спортом по утрам"], ["trois fois par semaine", "три раза в неделю"],
                   ["j’en prépare toujours trop", "я всегда готовлю слишком много"], ["je ne bois pas de café", "я не пью кофе"],
                   ["une liste commune", "общий список"], ["faire les courses", "ходить за продуктами"], ["n’hésitez pas à…", "не стесняйтесь…"]],
    },
    "observe": {
        "intro": "Что заменяют en и y в сообщении Тома:",
        "table": [["une salle près de chez vous ? → j’y irai", "y = туда (место)"], ["trop de plats → j’en prépare trop", "en = этого (de + сущ.)"],
                  ["vous mangerez de ça → vous en mangerez", "en = этого"], ["je fais du riz, de la soupe, des pâtes", "сколько-то: du, de la, des"],
                  ["je ne bois pas de café", "после отрицания — просто de"]],
        "qs": [C("« J’y irai » — y заменяет…", ["à la salle (место)", "du sport", "le matin", "Tom"]),
               G("Du thé ? Oui, j’___ bois beaucoup.", "du thé → местоимение", "en")],
        "rule": "Что заменяют en и y? Ответь одной строкой.",
        "model": "Y заменяет место или à + существительное: j’y vais (à la salle). En заменяет de + существительное и количество: j’en bois (du thé), "
                 "j’en ai deux (deux frères). Оба стоят перед глаголом.",
    },
    "theory": [
        th("Партитивы: du, de la, de l’, des", "Неопределённое количество: еда, напитки, абстрактное («немного», «какой-то»).",
           table=[["du pain, du riz", "хлеб, рис"], ["de la soupe, de l’eau", "суп, вода"], ["des pâtes, des légumes", "макароны, овощи"]]),
        th("После отрицания и количества — de", "Ne … pas de, beaucoup de, un peu de, trop de, un kilo de — без артикля.",
           exs=[["Je ne bois pas de café.", "Я не пью кофе."], ["Il y a beaucoup de bruit.", "Много шума."], ["un kilo de pommes", "килограмм яблок"]]),
        th("En — «этого, из этого»", "Заменяет de + существительное; число или количество остаётся в конце.",
           table=[["Tu veux du thé ? — Oui, j’en veux.", "Хочешь чаю? — Да, хочу."], ["Tu as des frères ? — J’en ai deux.", "У тебя есть братья? — Двое."],
                  ["Il n’y en a plus.", "Больше нет."]]),
        th("Y — «туда, там, об этом»", "Заменяет место (à, dans, chez…) и à + вещь.",
           table=[["Tu vas à Bordeaux ? — J’y vais demain.", "Едешь в Бордо? — Еду завтра."], ["Tu penses au déménagement ? — J’y pense tout le temps.", "Думаешь о переезде? — Всё время."]]),
    ],
    "topics": [topic("t-en-y", "En и y",
                     ("Du pain ? J’… achète tous les jours.", ["en", "y", "le"]),
                     ("Lyon ? J’… habite depuis un an.", ["y", "en", "la"]),
                     ("Je ne mange pas … viande.", ["de", "de la", "la"]))],
    "exercises": [
        Q("Le matin, je bois ___ thé.", ["du", "de", "le", "des"]),
        Q("Je ne mange pas ___ viande.", ["de", "de la", "la", "du"]),
        Q("Il y a beaucoup ___ monde dans la cuisine.", ["de", "du", "des", "le"]),
        G("Tu veux du gâteau ? — Oui, j’___ veux bien.", "du gâteau → местоимение", "en"),
        G("Tu vas à la salle de sport ? — Oui, j’___ vais le matin.", "à la salle → местоимение", "y"),
        G("Combien de colocataires as-tu ? — J’___ ai trois.", "количество → местоимение", "en"),
        G("Tu penses à la visite ? — Oui, j’___ pense.", "à la visite → местоимение", "y"),
        G("Du lait ? Il n’y ___ a plus !", "больше нет (молока)", "en"),
        L("J’en ai deux.", ["j’en ai deux", "j’y ai deux", "je n’ai pas deux"], 0),
        T("Хочешь кофе? — Нет, спасибо, я не пью кофе.", "Tu veux du café ? — Non, merci, je ne bois pas de café.", "Tu veux du café ? Non, merci, je ne bois pas de café."),
        T("Бордо? Я поеду туда в марте.", "Bordeaux ? J’y irai en mars.", "Bordeaux ? J’y vais en mars."),
        O("Собери: «Я там больше не живу»", ["Je", "n’y", "habite", "plus"], "Je n’y habite plus."),
        Q("TCF · Des fruits ? Achètes-___ au marché, ils sont meilleurs.", ["en", "y", "les", "leur"]),
        P(5, "Быт: что ты обычно ешь или пьёшь? Партитивы: du, de la, des или beaucoup de.", "Je mange beaucoup de légumes et je bois du thé",
          r"\b(du|de la|de l'|des|de)\b", "du / de la / des или beaucoup de", words=(5, 14)),
        P(5, "Твоя привычка с en или y: куда ты часто ходишь или чего у тебя много.", "Le marché ? J’y vais tous les samedis",
          r"(\by\b|\ben\b)", "местоимение y или en перед глаголом", words=(4, 12)),
    ],
    "sprint": [
        Q("Tu veux ___ eau ?", ["de l’", "du", "de la", "des"]),
        Q("Je n’ai pas ___ voiture.", ["de", "une", "la", "d’une"]),
        Q("Des enfants ? Oui, j’___ ai deux.", ["en", "y", "les", "leur"]),
        Q("Le marché ? On ___ va samedi.", ["y", "en", "le", "lui"]),
        Q("Elle boit beaucoup ___ café.", ["de", "du", "le", "des"]),
        Q("Du lait ? Il n’y ___ a plus.", ["en", "y", "le", "a"]),
        Q("Si tu ___ le temps, viens m’aider.", ["as", "auras", "aurais", "avais"]),
        Q("Si j’étais toi, je ___ à la propriétaire.", ["téléphonerais", "téléphonerai", "téléphonais", "téléphone"]),
        Q("Vous ___ me rappeler, s’il vous plaît ?", ["pourriez", "pourrions", "pourraient", "pourrais"]),
        Q("Il y a deux ans, je ___ à Bordeaux.", ["suis arrivée", "arrivais", "arriverai", "arrive"]),
    ],
    "wtext": {
        "intro": "Разбор образца: так выглядит часть 5 у Тома. Замени подчёркнутые детали своими.",
        "model": "Je fais du sport le matin : vous connaissez [une salle] près de chez vous ? Si oui, j’y irai [trois fois par semaine]. "
                 "Je cuisine souvent : je fais [des pâtes, du riz, de la soupe].",
        "micro": [
            P(5, "Детали 1–2: твоё место рядом с домом и как часто ты туда будешь ходить (с y).", "Il y a un parc près de chez vous ? Si oui, j’y irai le dimanche",
              r"\by\b", "y перед глаголом: j’y irai…", words=(6, 16)),
            P(5, "Деталь 3: что ты готовишь (du, de la, des).", "du riz, de la soupe et des salades", r"\b(du|de la|de l'|des)\b", "du / de la / des",
              pre="Je cuisine souvent : je fais ", words=(3, 12)),
        ],
    },
    "wrap": {"task": "Доделай недоделанное или перечитай сообщение Тома и свой каркас вслух.",
             "can": ["сказать «сколько-то»: du, de la, des — и de после отрицания", "заменить de + существительное на en", "заменить место на y"]},
})

# ================================================================ 20.11 · урок 2.5 · TCF-день
DAYS.append({
    "date": "2026-11-20", "type": "учебный", "unit": 2, "lesson": "2.5", "minutes": 210,
    "topic": "TCF-день: серия № 16 и итог недели",
    "steps": tcf_day_steps(16, msc(2, 2), listen("_1UZgVgBJeU", "What’s in Your Fridge: French People Answer | Easy French 171", "Easy French", "13:42",
                                                 "1. Посмотри с французскими субтитрами: для 4 человек запиши 3 продукта из холодильника — с du, de la или des. "
                                                 "2. Выпиши 3 фразы с en или с «pas de». 3. Shadowing: повтори вслух 5 ответов вслед за людьми.")),
    "warmup": [
        G("Du thé ? Oui, j’___ veux.", "du thé → местоимение", "en"),
        G("Tu vas au marché ? — Oui, j’___ vais.", "au marché → местоимение", "y"),
        G("Je ne mange pas ___ viande.", "после отрицания", "de"),
        G("Si tu ___ fatiguée, repose-toi.", "être · реальное", "es"),
        G("Si j’___ le temps, je viendrais.", "avoir · воображаемое", "avais"),
    ],
    "exercises": [
        Q("Demain, je ___ tôt.", ["partirai", "partirais", "partais", "suis partie"]),
        Q("Je ___ un renseignement, s’il vous plaît.", ["voudrais", "voudrai", "voulais", "voudrait"]),
        G("Si tu ___, on dîne ensemble.", "vouloir · реальное", "veux"),
        G("Si j’étais riche, j’___ une maison.", "acheter · воображаемое", "achèterais"),
        G("Quand je ___ en France, je chercherai un appartement.", "être · quand + futur", "serai"),
        G("Du fromage ? J’___ achète au marché.", "du fromage → местоимение", "en"),
        G("Bordeaux ? Nous ___ allons en mars.", "Bordeaux → местоимение", "y"),
        Q("Je ne bois jamais ___ alcool.", ["d’", "de l’", "l’", "un"]),
        T("Если у тебя будут вопросы, напиши мне.", "Si tu as des questions, écris-moi."),
        T("На твоём месте я бы взяла эту комнату.", "Si j’étais toi, je prendrais cette chambre.", "À ta place, je prendrais cette chambre."),
        D("Si vous voulez, vous pourrez visiter samedi."),
        O("Собери: «Сколько их у тебя?»", ["Combien", "en", "as-tu", "?"], "Combien en as-tu ?"),
    ],
    "sprint": [
        Q("Nous ___ la réponse demain.", ["aurons", "aurions", "avions", "avons eu"]),
        Q("Si j’___ ton numéro, je t’appellerais.", ["avais", "aurais", "aurai", "ai"]),
        Q("Tu ___ demander au propriétaire.", ["devrais", "devrait", "devriez", "devraient"]),
        Q("Des pommes ? Prends-___ trois.", ["en", "y", "les", "leur"]),
        Q("L’été prochain, ils ___ à Nice.", ["iront", "iraient", "allaient", "sont allés"]),
        Q("Je n’ai pas ___ temps aujourd’hui.", ["de", "du", "le", "un"]),
        Q("Si elle vient, nous ___ au restaurant.", ["irons", "irions", "allions", "sommes allés"]),
        Q("Quand j’étais petite, nous ___ chez ma grand-mère le dimanche.", ["allions", "irons", "irions", "sommes allés"]),
        Q("Je vis en France ___ un an.", ["depuis", "il y a", "pendant", "dans"]),
        Q("Elle s’est ___ tôt ce matin.", ["levée", "levé", "levés", "lever"]),
    ],
    "wtext": {
        "intro": "Перед субботой: спираль. Перестрой одну фразу из рассказа юнита 1 в гипотезу.",
        "micro": [P(4, "Микрозадание: если бы ты всё ещё жила в своём городе… Si j’étais encore à …, je … (conditionnel).",
                    "Si j’étais encore à Moscou, je verrais mes amis plus souvent", r"^si .*\bétais\b.*" + COND,
                    "si + étais…, потом conditionnel на -rais", words=(6, 16))],
    },
    "wrap": {"task": "Доделай недоделанное. Вопросы серии, где ошиблась, — в карточки.",
             "can": ["сделать «структуры языка» и чтение TCF на время", "разобрать свои ошибки и превратить их в карточки"]},
})

# ================================================================ 21.11 · урок 2.6 · финал юнита
PP_18_22 = {
    "gloss": [["une fleur à trois pétales", "цветок с тремя лепестками"], ["les racines", "корни"], ["une montagne", "гора"], ["l’écho", "эхо"],
              ["un jardin fleuri de roses", "сад, полный роз"], ["pleurer", "плакать"], ["un renard", "лис"], ["apprivoiser", "приручить"],
              ["créer des liens", "создавать узы"], ["unique au monde", "единственный на свете"], ["un aiguilleur", "стрелочник"],
              ["l’essentiel est invisible pour les yeux", "самого главного глазами не увидишь"]],
    "quiz": [
        C("Глава 18. Что цветок в пустыне говорит о людях?", ["у них нет корней, их носит ветер", "они живут в больших городах", "они очень добрые"]),
        C("Глава 19. Кто отвечал принцу на высокой горе?", ["эхо", "гора", "лётчик"]),
        C("Глава 20. Почему принц заплакал в саду роз?", ["он думал, что его роза единственная на свете", "розы его укололи", "он потерял свою розу"]),
        C("Глава 21. Что значит « apprivoiser », по словам лиса?", ["создать узы", "поймать", "накормить"]),
        C("Какой секрет лис дарит принцу?", ["зорко одно лишь сердце: самого главного глазами не увидишь", "все розы одинаковые", "людям нельзя доверять"]),
        C("Глава 22. Что, по словам стрелочника, знают только дети?", ["чего они ищут", "куда идут поезда", "который час"]),
    ],
}

DAYS.append({
    "date": "2026-11-21", "type": "финал", "unit": 2, "lesson": "2.6", "minutes": 120,
    "topic": "Финал юнита: сообщение соседям, Le Petit Prince, Lupin",
    "steps": final_steps("60–120",
                         dict({"title": "Le Petit Prince", "chapters": "18–22", "url": PETIT_PRINCE,
                               "task": "Читай вслух. Нажимай на незнакомые слова и добавляй нужные в карточки. Глава 21 — про лиса — самая известная в книге."}, **PP_18_22),
                         2, "Лови планы и гипотезы: futur simple и si… — выпиши 5 фраз в поле ниже."),
    "wtext": {
        "intro": "Сайт собрал твои куски за неделю в черновик. Доведи его до 60–120 слов: обращение, связки (d’abord, ensuite, aussi, mais), прощание и подпись. "
                 "Потом скопируй запрос для Claude, исправь 3 места, которые он отметит, и прочитай текст вслух.",
        "checklist": ["обращение: Bonjour à tous ! / Salut !", "все 5 частей: кто я, мои планы, пожелания, условия, быт",
                      "минимум 3 формы futur simple", "вежливые просьбы в conditionnel: je voudrais, pourriez-vous",
                      "одна фраза с si + présent и одна с si + imparfait", "en или y хотя бы по разу", "прощание и подпись: À bientôt ! + имя",
                      "от 60 до 120 слов: больше — тоже ошибка"],
    },
    "wrap": {"task": "Итог юнита. Отметь, что получается, — честно, без спешки. Что пока не получается, повторится спиралью в следующих юнитах.",
             "unit": True, "can": ["прочитать своё сообщение вслух без запинок"]},
})

# Перевод фразы после ответа (разминка, упражнения, спринт); ключ — full_sentence() из sentences.py.
TR = {
    "Avant, j’habitais à Moscou.": "Раньше я жила в Москве.",
    "Soudain, le téléphone a sonné.": "Вдруг зазвонил телефон.",
    "Les clés ? Je les ai trouvées.": "Ключи? Я их нашла.",
    "Je suis arrivée il y a deux mois.": "Я приехала два месяца назад.",
    "Demain, j’appellerai mes parents.": "Завтра я позвоню родителям.",
    "L’année prochaine, nous vivrons en France.": "В следующем году мы будем жить во Франции.",
    "Tu auras le temps ce soir ?": "У тебя будет время сегодня вечером?",
    "Ils viendront samedi en train.": "Они приедут в субботу на поезде.",
    "Quand tu arriveras à Bordeaux, appelle-moi !": "Когда приедешь в Бордо, позвони мне!",
    "Je parlerai avec le propriétaire.": "Я поговорю с хозяином квартиры.",
    "Nous ferons les courses.": "Мы сходим за продуктами.",
    "Nous verrons ce qui se passera.": "Посмотрим, что будет.",
    "L’année prochaine, il y aura plus de touristes à Bordeaux.": "В следующем году в Бордо будет больше туристов.",
    "Demain, il fera beau.": "Завтра будет хорошая погода.",
    "Nous serons à Lyon la semaine prochaine.": "На следующей неделе мы будем в Лионе.",
    "Quand tu seras grande, tu comprendras.": "Когда вырастешь, поймёшь.",
    "Je ne pourrai pas venir lundi prochain.": "Я не смогу прийти в следующий понедельник.",
    "Demain, ils prendront le train de 8 heures.": "Завтра они поедут поездом в 8 часов.",
    "Vous viendrez demain à quelle heure ?": "Во сколько вы придёте завтра?",
    "L’été prochain, j’irai en Bretagne.": "Следующим летом я поеду в Бретань.",
    "Quand j’étais petite, nous allions souvent à la mer.": "Когда я была маленькой, мы часто ездили на море.",
    "J’habite à Lyon depuis deux ans.": "Я живу в Лионе два года.",
    "Demain, j’irai à la banque.": "Завтра я схожу в банк.",
    "Nous aurons le temps ce week-end.": "На выходных у нас будет время.",
    "Quand tu arriveras, appelle-moi.": "Когда приедешь, позвони мне.",
    "Il fera beau demain.": "Завтра будет хорошая погода.",
    "Avant, nous habitions près de la gare.": "Раньше мы жили рядом с вокзалом.",
    "Pourriez-vous m’aider, s’il vous plaît ?": "Не могли бы вы мне помочь, пожалуйста?",
    "J’aimerais habiter au centre-ville.": "Мне бы хотелось жить в центре.",
    "Tu devrais visiter l’appartement avant de signer.": "Тебе стоит посмотреть квартиру, прежде чем подписывать.",
    "Ce serait possible de visiter samedi ?": "Можно было бы посмотреть в субботу?",
    "Nous aurions besoin d’une chambre meublée.": "Нам нужна была бы комната с мебелью.",
    "Je voudrais une chambre calme.": "Я хотела бы тихую комнату.",
    "Vous pourriez fermer la fenêtre ?": "Не могли бы вы закрыть окно?",
    "Tu devrais appeler le propriétaire.": "Тебе стоит позвонить хозяину квартиры.",
    "Excusez-moi, vous auriez l’heure, s’il vous plaît ?": "Извините, вы не подскажете, который час?",
    "Je voudrais un café, s’il vous plaît.": "Кофе, пожалуйста.",
    "Vous pourriez m’aider ?": "Не могли бы вы мне помочь?",
    "À ta place, je chercherais un appartement plus petit.": "На твоём месте я бы искала квартиру поменьше.",
    "Ce serait génial de vivre au bord de la mer, mais c’est trop cher.": "Было бы здорово жить у моря, но это слишком дорого.",
    "Tu as l’air fatiguée : tu devrais te coucher plus tôt.": "Ты выглядишь усталой: тебе стоит ложиться пораньше.",
    "Il aimerait visiter la chambre samedi, si c’est possible.": "Он хотел бы посмотреть комнату в субботу, если можно.",
    "Vous auriez une chambre libre pour ce soir ?": "У вас не найдётся свободного номера на сегодня?",
    "Demain, nous irons chez le propriétaire.": "Завтра мы пойдём к хозяину квартиры.",
    "Quand j’étais étudiante, je vivais dans une colocation.": "Когда я была студенткой, я жила в общей квартире.",
    "Les photos ? Je les ai envoyées hier.": "Фотографии? Я их отправила вчера.",
    "Je voudrais savoir si la chambre est libre.": "Я хотела бы узнать, свободна ли комната.",
    "Pourriez-vous m’envoyer l’adresse ?": "Не могли бы вы прислать мне адрес?",
    "Tu devrais visiter avant de signer.": "Тебе стоит посмотреть, прежде чем подписывать.",
    "Demain, nous saurons la réponse.": "Завтра мы узнаем ответ.",
    "Quand j’étais petite, j’adorais la neige.": "Когда я была маленькой, я обожала снег.",
    "Si tu veux, on peut dîner ensemble.": "Если хочешь, можем поужинать вместе.",
    "S’il pleut demain, je resterai chez moi.": "Если завтра будет дождь, я останусь дома.",
    "Si j’avais plus de temps, je ferais du sport.": "Если бы у меня было больше времени, я бы занималась спортом.",
    "Si tu viens samedi, je te montrerai la ville.": "Если придёшь в субботу, я покажу тебе город.",
    "Si nous habitions à Paris, nous paierions plus cher.": "Если бы мы жили в Париже, мы бы платили больше.",
    "Si vous avez des questions, écrivez-moi.": "Если у вас есть вопросы, пишите мне.",
    "Si j’étais toi, je prendrais cette chambre.": "На твоём месте я бы взяла эту комнату.",
    "Si j’avais le temps, je viendrais.": "Если бы у меня было время, я бы пришла.",
    "Si j’étais toi, j’attendrais.": "На твоём месте я бы подождала.",
    "Je serais heureuse si vous pouviez me répondre rapidement.": "Я была бы рада, если бы вы могли ответить мне побыстрее.",
    "Si tu veux, je t’attends.": "Если хочешь, я тебя подожду.",
    "S’il fait beau, on ira au parc.": "Если будет хорошая погода, пойдём в парк.",
    "Si j’avais une voiture, je partirais en Bretagne.": "Если бы у меня была машина, я бы поехала в Бретань.",
    "Si nous étions riches, nous voyagerions.": "Если бы мы были богаты, мы бы путешествовали.",
    "Si vous êtes libres, venez dîner !": "Если вы свободны, приходите на ужин!",
    "Qu’est-ce que tu ferais si tu gagnais au loto ?": "Что бы ты сделала, если бы выиграла в лотерею?",
    "Si elle a le temps, elle t’appellera.": "Если у неё будет время, она тебе позвонит.",
    "Pourriez-vous me dire où est la gare ?": "Не могли бы вы сказать, где вокзал?",
    "L’année prochaine, il aura 30 ans.": "В следующем году ему будет 30.",
    "Hier, j’ai oublié mes clés au bureau.": "Вчера я забыла ключи на работе.",
    "Si tu veux, on va au cinéma.": "Если хочешь, пойдём в кино.",
    "Si j’avais le temps, je lirais plus.": "Если бы у меня было время, я бы больше читала.",
    "S’il pleut demain, je prendrai le bus.": "Если завтра будет дождь, я поеду на автобусе.",
    "Nous aimerions visiter samedi.": "Мы хотели бы посмотреть в субботу.",
    "Le matin, je bois du thé.": "Утром я пью чай.",
    "Je ne mange pas de viande.": "Я не ем мяса.",
    "Il y a beaucoup de monde dans la cuisine.": "На кухне много народу.",
    "Tu veux du gâteau ? — Oui, j’en veux bien.": "Хочешь торта? — Да, с удовольствием.",
    "Tu vas à la salle de sport ? — Oui, j’y vais le matin.": "Ты ходишь в спортзал? — Да, хожу по утрам.",
    "Combien de colocataires as-tu ? — J’en ai trois.": "Сколько у тебя соседей по квартире? — Трое.",
    "Tu penses à la visite ? — Oui, j’y pense.": "Ты думаешь о просмотре? — Да, думаю.",
    "Du lait ? Il n’y en a plus !": "Молоко? Его больше нет!",
    "J’en ai deux.": "У меня их два.",
    "Je n’y habite plus.": "Я там больше не живу.",
    "Des fruits ? Achètes-en au marché, ils sont meilleurs.": "Фрукты? Покупай их на рынке, они вкуснее.",
    "Tu veux de l’eau ?": "Хочешь воды?",
    "Je n’ai pas de voiture.": "У меня нет машины.",
    "Des enfants ? Oui, j’en ai deux.": "Дети? Да, у меня их двое.",
    "Le marché ? On y va samedi.": "Рынок? Мы туда пойдём в субботу.",
    "Elle boit beaucoup de café.": "Она пьёт много кофе.",
    "Du lait ? Il n’y en a plus.": "Молоко? Его больше нет.",
    "Si tu as le temps, viens m’aider.": "Если у тебя есть время, приходи помочь.",
    "Si j’étais toi, je téléphonerais à la propriétaire.": "На твоём месте я бы позвонила хозяйке квартиры.",
    "Vous pourriez me rappeler, s’il vous plaît ?": "Не могли бы вы мне перезвонить, пожалуйста?",
    "Il y a deux ans, je suis arrivée à Bordeaux.": "Два года назад я приехала в Бордо.",
    "Du thé ? Oui, j’en veux.": "Чай? Да, хочу.",
    "Tu vas au marché ? — Oui, j’y vais.": "Ты идёшь на рынок? — Да, иду.",
    "Si tu es fatiguée, repose-toi.": "Если устала, отдохни.",
    "Demain, je partirai tôt.": "Завтра я уеду рано.",
    "Je voudrais un renseignement, s’il vous plaît.": "Я хотела бы кое-что узнать, пожалуйста.",
    "Si tu veux, on dîne ensemble.": "Если хочешь, поужинаем вместе.",
    "Si j’étais riche, j’achèterais une maison.": "Если бы я была богата, я бы купила дом.",
    "Quand je serai en France, je chercherai un appartement.": "Когда буду во Франции, я буду искать квартиру.",
    "Du fromage ? J’en achète au marché.": "Сыр? Я покупаю его на рынке.",
    "Bordeaux ? Nous y allons en mars.": "Бордо? Мы поедем туда в марте.",
    "Je ne bois jamais d’alcool.": "Я никогда не пью алкоголь.",
    "Si vous voulez, vous pourrez visiter samedi.": "Если хотите, сможете посмотреть в субботу.",
    "Combien en as-tu ?": "Сколько их у тебя?",
    "Nous aurons la réponse demain.": "Мы узнаем ответ завтра.",
    "Si j’avais ton numéro, je t’appellerais.": "Если бы у меня был твой номер, я бы тебе позвонила.",
    "Tu devrais demander au propriétaire.": "Тебе стоит спросить хозяина квартиры.",
    "Des pommes ? Prends-en trois.": "Яблоки? Возьми три.",
    "L’été prochain, ils iront à Nice.": "Следующим летом они поедут в Ниццу.",
    "Je n’ai pas de temps aujourd’hui.": "У меня сегодня нет времени.",
    "Si elle vient, nous irons au restaurant.": "Если она придёт, мы пойдём в ресторан.",
    "Quand j’étais petite, nous allions chez ma grand-mère le dimanche.": "Когда я была маленькой, по воскресеньям мы ездили к бабушке.",
    "Je vis en France depuis un an.": "Я живу во Франции год.",
    "Elle s’est levée tôt ce matin.": "Сегодня утром она встала рано.",
}
