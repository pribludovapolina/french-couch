# -*- coding: utf-8 -*-
"""Неделя 30.11–05.12: юнит 4 « Raconter autrement ». Урок 4.1 попадает в ноябрь (month2.json), остальные — в декабрь.

Тексты (кот Мину, письмо Клары, бюро находок, письмо Инес) написаны для уроков. Видео и RFI проверены 08.12.2026.
Идентификаторы — ключи прогресса: только дописывать в конец.
"""
from units_common import (W, COND, PQP, VF, P, Q, lesson_steps, listen, rfi, msc, tv5b1, tcf_day_steps, final_steps, sunday,  # noqa: F401
                          PARURE, C, L, G, J, O, D, T, M, th, topic)

UNIT = {
    "id": 4, "name": "Raconter autrement",
    "situation": "Пересказать чужую историю или новость: что случилось, что было до этого, кто что сказал.",
    "can": [
        "показать, что случилось раньше другого события (plus-que-parfait)",
        "передать чужие слова и вопросы: il a dit que…, elle m’a demandé si…",
        "уточнить «тот, кто» и «то, что»: celui qui, ce que",
        "сказать «больше не, никогда, ничего, никого, только»",
        "написать другу о необычной истории на 120–150 слов — письменное задание 2 формата TCF",
    ],
    "task": "Vous avez entendu à la radio une histoire étonnante. Vous écrivez un message à un ami pour la lui raconter : ce qui s’était passé avant, "
            "ce qui est arrivé, ce que les gens ont dit et ce que vous en pensez. (120–150 mots)",
    "min": 120, "max": 150, "tcf": 2, "level": "B1-, цель — B1",
    "grammar": "plus-que-parfait, косвенная речь и согласование времён, celui qui / celui que / ce qui / ce que, отрицания ne… plus / jamais / rien / personne / que",
    "parts": [
        {"n": 1, "fr": "Le contexte", "ru": "обращение, где и когда это случилось"},
        {"n": 2, "fr": "Avant", "ru": "что произошло до этого (plus-que-parfait)"},
        {"n": 3, "fr": "L’événement", "ru": "что случилось: фон и события"},
        {"n": 4, "fr": "Les témoins", "ru": "кто что сказал (косвенная речь)"},
        {"n": 5, "fr": "Mon avis", "ru": "что ты думаешь: ce qui, отрицания"},
    ],
}

DAYS = [sunday("2026-11-29")]

# ================================================================ 30.11 · урок 4.1 · plus-que-parfait
DAYS.append({
    "date": "2026-11-30", "type": "учебный", "unit": 4, "lesson": "4.1", "minutes": 210, "unitStart": True,
    "topic": "Plus-que-parfait: что было до этого",
    "steps": lesson_steps(
        listening={"items": rfi("1. Открой последний выпуск и послушай его дважды: сначала без текста, потом с транскрипцией на странице выпуска. "
                                "2. Выбери одну новость и запиши 3 факта: кто, что сделал, когда. "
                                "3. Найди в транскрипции 2 формы plus-que-parfait (avait… / était…) и выпиши их вместе с переводом.")},
        course=msc(4, 1)),
    "warmup": [
        G("Tu as écrit à tes parents ? — Oui, je ___ ai écrit.", "à mes parents → местоимение", "leur"),
        G("C’est le projet ___ je t’ai parlé.", "parler de", "dont"),
        G("___ au métro, j’arrive vite.", "благодаря", "Grâce"),
        G("Mon bureau est plus petit que le ___ .", "твой", "tien"),
        G("Avant, je ___ à Moscou.", "vivre · imparfait", "vivais"),
    ],
    "doc": {
        "title": "Le chat qui avait traversé la ville",
        "who": "Новость о кошке, которая нашлась через два года. Текст написан для урока по образцу коротких новостей: сначала событие, потом то, что было до него.",
        "pre": C("Заголовок: « Le chat qui avait traversé la ville ». Что это за текст?", ["необычная новость", "рецепт", "реклама зоомагазина", "прогноз погоды"]),
        "listen": "Шаг 1. Послушай новость без текста и ответь на вопросы TCF. Шаг 2. Открой текст и найди, что произошло раньше главного события.",
        "text": "Une drôle d’histoire à Toulouse. En 2024, Minou, le chat de la famille Martin, avait disparu pendant un déménagement. La famille l’avait cherché partout : "
                "elle avait mis des affiches dans tout le quartier et elle avait appelé tous les vétérinaires de la ville. Après trois mois, les enfants avaient perdu espoir. "
                "Mardi dernier, une voisine a trouvé un chat devant l’ancienne maison des Martin. Elle l’a emmené chez un vétérinaire, qui a lu sa puce électronique : "
                "c’était Minou ! L’animal avait traversé toute la ville pour retrouver son ancienne maison. Personne ne sait où il avait vécu pendant deux ans. "
                "La famille est venue le chercher le soir même.",
        "ru": "Забавная история в Тулузе. В 2024 году кот семьи Мартен Мину пропал во время переезда. Семья искала его повсюду: развесила объявления по всему району "
              "и обзвонила всех ветеринаров города. Через три месяца дети потеряли надежду. В прошлый вторник соседка нашла кота перед старым домом Мартенов. "
              "Она отнесла его к ветеринару, который считал его электронный чип: это был Мину! Кот пересёк весь город, чтобы найти свой старый дом. "
              "Никто не знает, где он жил два года. Семья приехала за ним в тот же вечер.",
        "quiz": [
            Q("Quand Minou avait-il disparu ?", ["pendant un déménagement, en 2024", "mardi dernier", "il y a trois mois", "pendant les vacances"]),
            Q("Qu’est-ce que la famille avait fait pour le retrouver ?", ["des affiches et des appels aux vétérinaires", "une annonce à la télé", "rien du tout", "un message à la police"]),
            Q("Comment le vétérinaire a-t-il reconnu Minou ?", ["grâce à sa puce électronique", "grâce à une photo", "grâce à son collier", "la voisine le connaissait"]),
            VF("Minou a été retrouvé devant l’ancienne maison des Martin.", 0),
            VF("On sait où Minou avait vécu pendant deux ans.", 1),
            VF("La voisine avait déjà un chat.", 2),
        ],
        "hunt": {"q": "Охота на формы: нажми на причастие каждого plus-que-parfait (avait / avaient + …). Их 7.",
                 "forms": ["disparu", "cherché", "mis", "appelé", "perdu", "traversé", "vécu"]},
        "chunks": [["une drôle d’histoire", "забавная история"], ["pendant un déménagement", "во время переезда"], ["chercher partout", "искать повсюду"],
                   ["mettre des affiches", "развесить объявления"], ["perdre espoir", "потерять надежду"], ["mardi dernier", "в прошлый вторник"],
                   ["le soir même", "в тот же вечер"], ["personne ne sait", "никто не знает"]],
    },
    "observe": {
        "intro": "Два плана прошлого в новости:",
        "table": [["Mardi dernier, une voisine a trouvé un chat.", "главное событие: passé composé"], ["En 2024, Minou avait disparu.", "раньше главного события: plus-que-parfait"],
                  ["La famille l’avait cherché partout.", "avoir в imparfait + причастие"], ["L’animal avait traversé toute la ville.", "объяснение: что было до находки"]],
        "qs": [dict(C("Что случилось раньше?", ["Minou avait disparu", "une voisine a trouvé un chat"]), fixed=True),
               G("Il ___ traversé toute la ville.", "avoir в imparfait", "avait")],
        "rule": "Как образуется plus-que-parfait и когда он нужен? Ответь одной строкой.",
        "model": "Avoir или être в imparfait + причастие: j’avais vu, elle était partie. Он нужен, когда рассказываешь о прошлом и возвращаешься ещё дальше назад — "
                 "к тому, что было до главных событий. Avoir / être и согласование — как в passé composé.",
    },
    "theory": [
        th("Форма", "Avoir или être в imparfait + participe passé. Выбор avoir / être и согласование — как в passé composé.",
           table=[["j’avais fini", "я (уже) закончила"], ["tu avais vu", "ты (уже) видел"], ["elle était partie", "она (уже) ушла"],
                  ["nous nous étions rencontrés", "мы (уже) познакомились"], ["ils avaient perdu", "они (уже) потеряли"]]),
        th("Когда", "Действие раньше другого прошлого действия: «уже», «до этого», «к тому моменту».",
           exs=[["Quand je suis arrivée, le film avait commencé.", "Когда я пришла, фильм уже начался."], ["Il a retrouvé le chat qu’il avait perdu.", "Он нашёл кота, которого потерял."]]),
        th("В пересказе", "Новость часто начинается с события (passé composé), а потом объясняет, что было до него (plus-que-parfait).",
           exs=[["Une femme a retrouvé sa bague : elle l’avait perdue dans la mer en 2010.", "Женщина нашла кольцо: она потеряла его в море в 2010-м."]]),
        th("Подсказка для русского уха", "По-русски видно только по словам «уже», «до этого», «раньше». Если их можно вставить в рассказ о прошлом — скорее всего, нужен plus-que-parfait."),
    ],
    "topics": [topic("t-pqp", "Plus-que-parfait",
                     ("Quand je suis arrivée, le train … parti.", ["était", "est", "avait"]),
                     ("Il a retrouvé le livre qu’il … perdu.", ["avait", "a", "était"]),
                     ("Nous … déjà mangé.", ["avions", "étions", "aurions"]))],
    "exercises": [
        C("finir → j’___ (plus-que-parfait)", ["avais fini", "ai fini", "finissais"]),
        J("faire (plus-que-parfait)", [["j’", "avais fait"], ["tu", "avais fait"], ["il", "avait fait"], ["nous", "avions fait"], ["vous", "aviez fait"], ["ils", "avaient fait"]],
          q="faire в plus-que-parfait: «я (уже) сделала»"),
        G("Quand je suis arrivée, le film ___ déjà commencé.", "avoir · imparfait", "avait"),
        G("Elle était fatiguée parce qu’elle ___ mal dormi.", "avoir · раньше", "avait"),
        G("Nous ___ partis avant la pluie.", "être · imparfait", "étions"),
        G("Il m’a rendu le livre que je lui avais ___ .", "prêter · причастие", "prêté"),
        G("Quand la police est arrivée, les voleurs ___ partis.", "être · раньше", "étaient"),
        L("J’avais oublié mes clés.", ["j’ai oublié mes clés", "j’avais oublié mes clés", "j’oubliais mes clés"], 1),
        L("Elle était déjà partie.", ["elle est déjà partie", "elle était déjà partie", "elle partait déjà"], 1),
        T("Когда я пришла, все уже ушли.", "Quand je suis arrivée, tout le monde était déjà parti.", "Quand je suis arrivée, tout le monde était parti.",
          "Quand je suis arrivée, tous étaient déjà partis.", "Quand je suis arrivée, ils étaient déjà partis."),
        T("Я нашла кольцо, которое потеряла год назад.", "J’ai retrouvé la bague que j’avais perdue il y a un an.", "J’ai trouvé la bague que j’avais perdue il y a un an."),
        O("Собери: «Он уже уехал, когда я позвонила»", ["Il", "était déjà parti", "quand", "j’ai appelé"], "Il était déjà parti quand j’ai appelé."),
        Q("TCF · Elle n’a pas reconnu la ville : tout ___ changé depuis son départ.", ["avait", "était", "a", "aurait"]),
        P(1, "Контекст истории: где и когда это случилось? (целая фраза)", "La semaine dernière, à Lyon, une femme a trouvé un sac dans le métro",
          r"\b(dernier|dernière|hier|il y a|en 20\d\d|lundi|mardi|mercredi|jeudi|vendredi|samedi|dimanche|ce matin|un jour)\b", "когда: la semaine dernière, hier, il y a…", words=(6, 18)),
        P(2, "Что произошло до этого? Одна фраза в plus-que-parfait.", "Elle avait perdu son téléphone la veille", PQP, "plus-que-parfait: avait / était + причастие", words=(5, 14)),
    ],
    "sprint": [
        Q("Quand je suis arrivée, il ___ parti.", ["était déjà", "avait déjà", "est déjà", "serait déjà"]),
        Q("Elle a perdu le collier qu’on lui ___ offert.", ["avait", "était", "avaient", "étaient"]),
        Q("Le jour de l’examen, j’étais calme parce que j’___ beaucoup travaillé.", ["avais", "étais", "aurais", "avait"]),
        Q("Ils sont arrivés en retard : ils ___ le bus.", ["avaient raté", "étaient ratés", "rataient", "rateraient"]),
        Q("La police a retrouvé la voiture qu’on lui ___ volée.", ["avait", "était", "avaient", "étaient"]),
        Q("Quand nous sommes sortis, il ___ de pleuvoir.", ["avait arrêté", "était arrêté", "a arrêtée", "arrêterait"]),
        Q("Elle ___ partie avant la fin du film.", ["était", "avait", "a", "aurait"]),
        Q("Si j’avais le temps, je ___ plus souvent.", ["sortirais", "sortirai", "sortais", "sorti"]),
        Q("C’est la meilleure solution ___ j’ai trouvée.", ["que", "qui", "dont", "où"]),
        Q("Les clients ? Je ___ ai répondu hier.", ["leur", "les", "lui", "leurs"]),
    ],
    "wtext": {
        "intro": "Новый юнит: пересказ необычной истории в письме другу — задание 2 TCF. Выбери историю: услышанную по радио, прочитанную или выдуманную. "
                 "Сегодня — контекст и то, что было до события.",
        "micro": [P(2, "Микрозадание: что ещё герой твоей истории сделал раньше? Ещё одна фраза в plus-que-parfait.", "Il avait cherché son chat pendant des mois",
                    PQP, "plus-que-parfait", words=(5, 14))],
    },
    "wrap": {"task": "Доделай недоделанное или ещё раз послушай новость о Мину и перескажи её вслух в пяти фразах.",
             "can": ["образовать plus-que-parfait: avait / était + причастие", "показать, что было раньше в рассказе о прошлом", "понять новость, где события идут не по порядку"]},
})


# ================================================================ 01.12 · урок 4.2 · косвенная речь
DAYS.append({
    "date": "2026-12-01", "type": "учебный", "unit": 4, "lesson": "4.2", "minutes": 210,
    "topic": "Косвенная речь: il m’a dit que…",
    "steps": lesson_steps(
        listening={"items": listen("z9V-n6NyhbA", "What’s the Best Advice You’ve Been Given? | Easy French 233", "Easy French", "8:41",
                                   "1. Первый просмотр с французскими субтитрами: для 3 человек запиши, кто дал им совет (мама, друг, учитель…). "
                                   "2. Перескажи письменно 2 совета в косвенной речи: « Sa mère lui a dit que… ». "
                                   "3. По желанию: расскажи вслух лучший совет, который получила ты.")},
        course=msc(4, 2)),
    "warmup": [
        G("Quand je suis arrivée, le film ___ commencé.", "avoir · plus-que-parfait", "avait"),
        G("Elle ___ partie avant moi.", "être · plus-que-parfait", "était"),
        G("J’ai retrouvé les clés que j’avais ___ .", "perdre + согласование", "perdues"),
        G("Nous ___ déjà dîné.", "avoir · plus-que-parfait", "avions"),
        G("C’est la collègue ___ m’a aidée.", "подлежащее", "qui"),
    ],
    "doc": {
        "title": "Tu ne devineras jamais !",
        "who": "Письмо Клары подруге: она пересказывает телефонный разговор с хозяином квартиры. Написано для урока, почти вся речь — косвенная.",
        "pre": C("Клара пишет подруге после звонка хозяина квартиры. Что будет в письме?", ["пересказ разговора", "рецепт", "объявление о продаже", "приглашение на свадьбу"]),
        "listen": "Шаг 1. Послушай письмо без текста и ответь на вопросы. Шаг 2. Открой текст и найди, как Клара передаёт чужие слова.",
        "text": "Salut Léa ! Tu ne devineras jamais ce qui m’est arrivé. Hier, mon propriétaire m’a appelée. Il m’a dit qu’il vendait l’appartement et qu’il avait déjà trouvé "
                "un acheteur. Je lui ai demandé si je devais partir. Il m’a répondu que non : le nouveau propriétaire voulait garder les locataires. Ensuite, il m’a demandé "
                "quand je pourrais faire visiter l’appartement. Je lui ai dit que j’étais libre samedi. Et le plus drôle ? Il m’a expliqué que l’acheteur était… "
                "mon ancien collègue Thomas ! Il m’a promis qu’il ne changerait rien. On verra ! Bisous, Clara",
        "ru": "Привет, Леа! Ни за что не угадаешь, что со мной случилось. Вчера мне позвонил хозяин квартиры. Он сказал, что продаёт квартиру и уже нашёл покупателя. "
              "Я спросила, должна ли я съехать. Он ответил, что нет: новый хозяин хочет оставить жильцов. Потом он спросил, когда я смогу показать квартиру. "
              "Я сказала, что свободна в субботу. А самое смешное? Он объяснил, что покупатель — мой бывший коллега Тома! Он пообещал, что ничего не изменит. Посмотрим! Целую, Клара",
        "quiz": [
            Q("Pourquoi le propriétaire a-t-il appelé Clara ?", ["il vend l’appartement", "il augmente le loyer", "il veut faire des travaux", "il cherche une colocataire"]),
            Q("Que veut faire le nouveau propriétaire ?", ["garder les locataires", "habiter dans l’appartement", "revendre l’appartement", "faire des travaux"]),
            Q("Qui est l’acheteur ?", ["un ancien collègue de Clara", "le frère du propriétaire", "Léa", "un voisin"]),
            VF("Clara doit quitter l’appartement.", 1),
            VF("Clara est libre samedi.", 0),
            VF("Clara habite dans cet appartement depuis longtemps.", 2),
        ],
        "hunt": {"q": "Охота на формы: нажми на причастия глаголов, которыми вводят чужие слова (a dit, a demandé…). Их 7.",
                 "forms": ["dit", "demandé", "répondu", "expliqué", "promis"]},
        "chunks": [["tu ne devineras jamais", "ни за что не угадаешь"], ["ce qui m’est arrivé", "что со мной случилось"], ["trouver un acheteur", "найти покупателя"],
                   ["garder les locataires", "оставить жильцов"], ["faire visiter l’appartement", "показывать квартиру"], ["mon ancien collègue", "мой бывший коллега"],
                   ["il m’a promis que…", "он пообещал мне, что…"], ["on verra", "посмотрим"]],
    },
    "observe": {
        "intro": "Прямая речь хозяина и пересказ Клары:",
        "table": [["« Je vends l’appartement. »", "Il m’a dit qu’il vendait l’appartement."], ["« J’ai trouvé un acheteur. »", "…qu’il avait trouvé un acheteur."],
                  ["« Est-ce que je dois partir ? »", "Je lui ai demandé si je devais partir."], ["« Quand pourrez-vous faire visiter ? »", "Il m’a demandé quand je pourrais faire visiter."],
                  ["« Je ne changerai rien. »", "Il m’a promis qu’il ne changerait rien."]],
        "qs": [C("После « il m’a dit que… » présent становится…", ["imparfait", "passé composé", "futur"]), G("Il m’a demandé ___ j’étais libre.", "вопрос «да / нет»", "si")],
        "rule": "Что происходит со временами, когда пересказываешь в прошедшем (il a dit que…)? Ответь одной строкой.",
        "model": "Если вводный глагол в прошедшем, время сдвигается назад: présent → imparfait, passé composé → plus-que-parfait, futur → conditionnel. "
                 "Вопрос «да / нет» → si; quand, où, pourquoi остаются; est-ce que исчезает. Местоимения меняются по смыслу: je → il.",
    },
    "theory": [
        th("Косвенная речь в настоящем", "Il dit que…, elle demande si… — времена не меняются, меняются только лица.",
           exs=[["« Je suis fatiguée. » → Elle dit qu’elle est fatiguée.", "Она говорит, что устала."], ["« Tu viens ? » → Il demande si je viens.", "Он спрашивает, приду ли я."]]),
        th("Согласование времён", "Если вводный глагол в прошедшем (il a dit, elle m’a demandé), времена сдвигаются назад.",
           table=[["présent → imparfait", "« Je pars. » → Il a dit qu’il partait."], ["passé composé → plus-que-parfait", "« J’ai fini. » → Elle a dit qu’elle avait fini."],
                  ["futur → conditionnel", "« Je viendrai. » → Il a dit qu’il viendrait."], ["imparfait → imparfait", "без изменений"]]),
        th("Вопросы", "Да / нет → si (s’il). Quand, où, pourquoi, comment остаются. Qu’est-ce que → ce que. Порядок слов прямой, без инверсии и без вопросительного знака.",
           exs=[["« Où habites-tu ? » → Il m’a demandé où j’habitais.", "Он спросил, где я живу."], ["« Qu’est-ce que tu fais ? » → Elle m’a demandé ce que je faisais.", "Она спросила, что я делаю."]]),
        th("Глаголы-вводилки", "dire, répondre, expliquer, raconter, annoncer, promettre, demander, ajouter — в пересказе для TCF они разнообразят текст. "
                               "Demain → le lendemain, hier → la veille, ici → là."),
    ],
    "topics": [topic("t-indirect", "Косвенная речь",
                     ("« Je pars. » → Il a dit qu’il …", ["partait", "part", "partira"]),
                     ("« Tu as faim ? » → Elle m’a demandé … j’avais faim.", ["si", "que", "ce que"]),
                     ("« Je viendrai. » → Il a promis qu’il …", ["viendrait", "viendra", "venait"]))],
    "exercises": [
        Q("« Je suis malade. » → Il a dit qu’il ___ malade.", ["était", "est", "sera", "serait"]),
        Q("« Tu viens ce soir ? » → Elle m’a demandé ___ je venais ce soir.", ["si", "que", "ce que", "quand"]),
        G("« J’ai perdu mon sac. » → Elle a dit qu’elle ___ perdu son sac.", "passé composé → plus-que-parfait", "avait"),
        G("« Je viendrai demain. » → Il a promis qu’il ___ le lendemain.", "futur → conditionnel", "viendrait"),
        G("« Où travailles-tu ? » → Il m’a demandé ___ je travaillais.", "вопрос «где»", "où"),
        G("« Qu’est-ce que tu veux ? » → Elle m’a demandé ___ je voulais.", "qu’est-ce que → …", "ce que"),
        G("« Nous partons en vacances. » → Ils ont dit qu’ils ___ en vacances.", "présent → imparfait", "partaient"),
        L("Il m’a dit qu’il viendrait.", ["il m’a dit qu’il viendra", "il m’a dit qu’il viendrait", "il m’a dit qu’il venait"], 1),
        M("Соедини прямую речь и пересказ", [["« Je suis prête. »", "Elle a dit qu’elle était prête."], ["« J’ai fini. »", "Elle a dit qu’elle avait fini."],
                                             ["« Je finirai demain. »", "Elle a dit qu’elle finirait le lendemain."], ["« Tu es prête ? »", "Elle m’a demandé si j’étais prête."]]),
        T("Она сказала, что опоздает.", "Elle a dit qu’elle serait en retard.", "Elle m’a dit qu’elle serait en retard.", "Elle a dit qu’elle arriverait en retard.",
          "Elle m’a dit qu’elle arriverait en retard."),
        T("Он спросил меня, где я живу.", "Il m’a demandé où j’habitais.", "Il m’a demandé où je vivais."),
        O("Собери: «Он объяснил, что потерял ключи»", ["Il", "a expliqué", "qu’il", "avait perdu", "ses clés"], "Il a expliqué qu’il avait perdu ses clés."),
        Q("TCF · Le ministre a annoncé que les prix ___ en janvier.", ["baisseraient", "baissera", "baissent-ils", "baisser"]),
        P(4, "Кто что сказал в твоей истории? … a dit que… — со сдвигом времени.", "Le chauffeur a dit qu’il n’avait jamais vu ça",
          r"\b(a dit|ont dit|a expliqué|ont expliqué|a raconté|ont raconté|a répondu|ont répondu|a annoncé|a promis|a ajouté)\b.*\bqu", "вводный глагол в прошедшем + que", words=(6, 16)),
        P(4, "Чей-то вопрос в пересказе: … a demandé si / où / pourquoi…", "Une passante lui a demandé s’il avait besoin d’aide",
          r"\b(a demandé|ont demandé)\b.*\b(si|s'|où|pourquoi|quand|comment|ce que|ce qu')", "a demandé + si / où / pourquoi / ce que", words=(6, 16)),
    ],
    "sprint": [
        Q("Il a dit qu’il ___ fatigué.", ["était", "est-il", "soit", "serais"]),
        Q("Elle m’a demandé ___ j’avais faim.", ["si", "que", "ce que", "quoi"]),
        Q("Ils ont annoncé qu’ils ___ le mois suivant.", ["se marieraient", "se marierait", "se marierions", "se mariera"]),
        Q("Il m’a demandé ___ je faisais.", ["ce que", "qu’est-ce que", "que", "si"]),
        Q("Elle a expliqué qu’elle ___ son train.", ["avait raté", "avait ratée", "était ratée", "raterais"]),
        Q("Je lui ai demandé où il ___ .", ["habitait", "habite-t-il", "habiterait-il", "a-t-il habité"]),
        Q("Elle a promis qu’elle m’___ .", ["appellerait", "appellerais", "appelerait", "appellerions"]),
        Q("Quand je suis arrivée, ils ___ déjà mangé.", ["avaient", "étaient", "ont", "auraient"]),
        Q("___ la grève, il n’y a pas de bus.", ["À cause de", "Grâce à", "Parce que", "Puisque"]),
        Q("Ma voiture est vieille, mais la ___ est neuve.", ["tienne", "tien", "ta", "tiens"]),
    ],
    "wtext": {
        "intro": "Сегодня в каркас добавилась часть 4: кто что сказал.",
        "micro": [P(4, "Микрозадание: перескажи обещание или план кого-то из истории: … a dit qu’il / elle + conditionnel.", "La police a dit qu’elle chercherait le propriétaire",
                    r"\bqu.*" + COND, "que + conditionnel: viendrait, chercherait…", words=(6, 16))],
    },
    "wrap": {"task": "Доделай недоделанное или перечитай письмо Клары и перескажи вслух, что сказал хозяин.",
             "can": ["пересказать чужие слова: il a dit que…", "сдвинуть время: présent → imparfait, futur → conditionnel", "передать вопрос: elle m’a demandé si / où / ce que…"]},
})

# ================================================================ 02.12 · урок 4.3 · celui qui, ce que
DAYS.append({
    "date": "2026-12-02", "type": "учебный", "unit": 4, "lesson": "4.3", "minutes": 210,
    "topic": "Celui qui, ce que: тот, кто, и то, что",
    "steps": lesson_steps(
        listening={"items": listen("U-35z2fIK9A", "Connaissez-vous ces expressions journalistiques ?", "innerFrench", "13:07",
                                   "1. Посмотри с французскими субтитрами и выпиши 5 журналистских выражений с переводом — они пригодятся в пересказе новости. "
                                   "2. Найди 2 фразы с ce qui, ce que или celui qui. "
                                   "3. По желанию: перескажи вслух вчерашнюю новость, используя 2 новых выражения.")},
        course=msc(4, 3)),
    "warmup": [
        G("« Je suis fatiguée. » → Elle a dit qu’elle ___ fatiguée.", "présent → imparfait", "était"),
        G("« Tu viens ? » → Il m’a demandé ___ je venais.", "вопрос «да / нет»", "si"),
        G("« J’ai fini. » → Il a dit qu’il ___ fini.", "passé composé → plus-que-parfait", "avait"),
        G("« Je t’appellerai. » → Elle a promis qu’elle m’___ .", "futur → conditionnel", "appellerait"),
        G("Quand je suis arrivée, le train ___ parti.", "être · plus-que-parfait", "était"),
    ],
    "doc": {
        "title": "Les objets trouvés",
        "who": "Небольшой репортаж о бюро находок на французской железной дороге. Написан для урока.",
        "pre": C("Заголовок: « Les objets trouvés ». О чём текст?", ["о вещах, которые забывают в поездах", "о кладе", "о краже в музее", "о распродаже"]),
        "listen": "Шаг 1. Послушай репортаж без текста и ответь на вопросы. Шаг 2. Открой текст и найди «тот, кто» и «то, что».",
        "text": "Chaque année, des milliers d’objets sont oubliés dans les trains français. Ce que les voyageurs perdent le plus souvent ? Des téléphones, des clés et des parapluies. "
                "Mais il y a aussi des objets plus étonnants. Celui qui a oublié un violon dans un TGV pour Marseille l’a retrouvé deux jours plus tard. "
                "Celle qui avait laissé son chien dans un train de nuit a eu de la chance : un contrôleur l’avait gardé avec lui ! Selon les agents, ce qui les surprend "
                "le plus, ce sont les robes de mariée. Et les objets que personne ne vient chercher ? Ceux qui ne sont pas réclamés après quelques mois sont vendus aux enchères. "
                "Ce que les acheteurs préfèrent, ce sont les valises fermées : ils ne savent pas ce qu’il y a dedans !",
        "ru": "Каждый год во французских поездах забывают тысячи вещей. Что пассажиры теряют чаще всего? Телефоны, ключи и зонты. Но бывают и вещи поудивительнее. "
              "Тот, кто забыл скрипку в скоростном поезде до Марселя, нашёл её через два дня. Той, что оставила собаку в ночном поезде, повезло: контролёр держал её у себя! "
              "По словам сотрудников, больше всего их удивляют свадебные платья. А вещи, за которыми никто не приходит? Те, что не востребованы через несколько месяцев, "
              "продают на аукционе. Покупатели больше всего любят закрытые чемоданы: они не знают, что внутри!",
        "quiz": [
            Q("Qu’est-ce que les voyageurs perdent le plus souvent ?", ["des téléphones, des clés et des parapluies", "des violons", "des chiens", "des robes de mariée"]),
            Q("Qui a gardé le chien ?", ["un contrôleur", "la propriétaire", "un voyageur", "la police"]),
            Q("Que deviennent les objets que personne ne réclame ?", ["ils sont vendus aux enchères", "ils sont jetés", "ils sont donnés aux agents", "ils sont envoyés à Marseille"]),
            VF("Le violon a été retrouvé.", 0),
            VF("Les acheteurs préfèrent les valises ouvertes.", 1),
            VF("La plupart des objets sont rendus à leurs propriétaires.", 2),
        ],
        "hunt": {"q": "Охота на формы: нажми на celui, celle, ceux и на qui / que, которые связывают части фраз. Их 10.", "forms": ["celui", "celle", "ceux", "qui", "que"]},
        "chunks": [["les objets trouvés", "бюро находок, найденные вещи"], ["ce que les voyageurs perdent le plus souvent", "что пассажиры теряют чаще всего"],
                   ["celui qui a oublié…", "тот, кто забыл…"], ["avoir de la chance", "повезло"], ["ce qui les surprend le plus", "что их удивляет больше всего"],
                   ["vendre aux enchères", "продать на аукционе"], ["ce qu’il y a dedans", "что внутри"]],
    },
    "observe": {
        "intro": "«Тот, кто» и «то, что» в репортаже:",
        "table": [["Celui qui a oublié un violon…", "тот, кто (м. р.)"], ["Celle qui avait laissé son chien…", "та, кто (ж. р.)"],
                  ["Ceux qui ne sont pas réclamés…", "те, которые (мн. ч.)"], ["Ce que les voyageurs perdent…", "то, что — дополнение"],
                  ["Ce qui les surprend…", "то, что — подлежащее"]],
        "qs": [C("« Ce qui les surprend » — почему qui?", ["сразу после него глагол: это подлежащее", "это о человеке", "это вопрос"]),
               G("___ que je préfère, c’est l’hiver.", "то, что", "Ce")],
        "rule": "Чем ce qui отличается от ce que? Ответь одной строкой.",
        "model": "Ce qui / ce que = «то, что»: ce qui — подлежащее (ce qui m’intéresse), ce que — дополнение (ce que je veux). "
                 "Celui / celle / ceux / celles + qui / que = «тот / та / те, кто / который» — по роду и числу того, о ком речь.",
    },
    "theory": [
        th("Ce qui, ce que — «то, что»", "Правило то же, что у qui / que: qui — подлежащее, que — дополнение.",
           table=[["Ce qui m’intéresse, c’est l’histoire.", "Что меня интересует — это история."], ["Ce que je veux, c’est dormir.", "Чего я хочу — это спать."],
                  ["Dis-moi ce que tu penses.", "Скажи, что ты думаешь."]]),
        th("Celui, celle, ceux, celles", "«Тот, та, те» — по роду и числу того, о ком речь. Дальше qui, que, de или -ci / -là.",
           table=[["celui qui parle", "тот, кто говорит"], ["celle que j’ai vue", "та, которую я видела"], ["ceux qui sont partis", "те, кто ушли"],
                  ["mon train et celui de Paul", "мой поезд и поезд Поля"]]),
        th("Выделение", "Ce qui / ce que …, c’est … — удобная конструкция для текста: сначала тема, потом главное.",
           exs=[["Ce qui me surprend, c’est la rapidité.", "Что меня удивляет, так это скорость."]]),
        th("В косвенном вопросе", "Qu’est-ce qui / qu’est-ce que в пересказе становятся ce qui / ce que.",
           exs=[["« Qu’est-ce qui se passe ? » → Il demande ce qui se passe.", "Он спрашивает, что происходит."]]),
    ],
    "topics": [topic("t-celui", "Celui qui, ce que",
                     ("… m’intéresse, c’est la musique.", ["Ce qui", "Ce que", "Celui qui"]),
                     ("Prends … tu veux.", ["ce que", "ce qui", "que"]),
                     ("Ta robe et … de ta sœur", ["celle", "celui", "ce"]))],
    "exercises": [
        Q("___ m’intéresse, c’est la musique.", ["Ce qui", "Ce que", "Celui qui", "Qui"]),
        Q("Je ne comprends pas ___ tu dis.", ["ce que", "ce qui", "que", "qu’est-ce que"]),
        Q("Mon téléphone est vieux, ___ de ma sœur est neuf.", ["celui", "celle", "ce", "ceux"]),
        G("___ qui arrive en retard paie le café !", "тот, кто", "Celui"),
        G("Cette robe ? C’est ___ que j’ai achetée à Paris.", "та (robe)", "celle"),
        G("___ qui veulent venir sont les bienvenus.", "те, кто", "Ceux"),
        G("Dis-moi ___ se passe.", "то, что (подлежащее)", "ce qui"),
        G("Prends ___ tu veux.", "то, что (дополнение)", "ce que"),
        L("Ce qui compte, c’est la santé.", ["ce qui compte", "ce que je compte", "celui qui compte"], 0),
        T("То, что я люблю, — это путешествовать.", "Ce que j’aime, c’est voyager.", "Ce que j’adore, c’est voyager."),
        T("Те, кто работает из дома, экономят время.", "Ceux qui travaillent de chez eux gagnent du temps.", "Ceux qui travaillent à la maison gagnent du temps.",
          "Ceux qui travaillent de chez eux économisent du temps.", "Ceux qui travaillent à la maison économisent du temps."),
        O("Собери: «Он спросил, что случилось»", ["Il", "a demandé", "ce qui", "s’était passé"], "Il a demandé ce qui s’était passé."),
        Q("TCF · Parmi tous les candidats, ___ qui ont réussi recevront un mail.", ["ceux", "celui", "ce", "celle"]),
        P(3, "Главное событие: что случилось? Начни с « Ce qui… » или « Ce que… ».", "Ce qui est incroyable, c’est que le chat a traversé toute la ville",
          r"^ce (qui|que|qu')", "начало: Ce qui… / Ce que…", words=(8, 20)),
        P(5, "Твоё мнение о героях истории: celui qui / celle qui / ceux qui…", "Celle qui a trouvé le sac est vraiment honnête",
          r"\b(celui|celle|ceux|celles) (qui|que|qu')", "celui / celle / ceux + qui / que", words=(6, 16)),
    ],
    "sprint": [
        Q("___ me plaît ici, c’est le calme.", ["Ce qui", "Ce que", "Celui qui", "Qu’est-ce qui"]),
        Q("Je sais ___ tu penses.", ["ce que", "ce qui", "qu’est-ce que", "que"]),
        Q("Ta valise est lourde, ___ est légère.", ["la mienne", "le mien", "celle", "la mien"]),
        Q("De tous mes collègues, Paul est ___ que je préfère.", ["celui", "celle", "ce", "ceux"]),
        Q("Elle m’a demandé ___ s’était passé.", ["ce qui", "ce que", "qu’est-ce qui", "que"]),
        Q("Ces chaussures ? Ce sont ___ de ma sœur.", ["celles", "ceux", "celle", "ce"]),
        Q("Il a dit qu’il ___ en retard.", ["serait", "sera-t-il", "soit", "serai"]),
        Q("Elle m’a demandé ___ j’étais libre.", ["si", "que", "ce que", "qu’est-ce que"]),
        Q("Quand je suis rentrée, mon frère ___ tout mangé !", ["avait", "était", "aurait", "avaient"]),
        Q("Grâce ___ amis, j’ai trouvé un appartement.", ["à mes", "de mes", "pour mes", "mes"]),
    ],
    "wtext": {
        "intro": "Сегодня соединяем куски и рассказываем историю вслух.",
        "show": [["2026-11-30", "e15"], ["2026-12-01", "e14"]],
        "micro": [P(3, "Микрозадание: событие двумя частями — фон (imparfait) и событие (passé composé) с soudain / alors / tout à coup.",
                    "Il faisait nuit et soudain le chat est entré dans le jardin", r"\b(soudain|alors|tout à coup)\b", "soudain / alors / tout à coup + событие", words=(8, 20))],
        "dialog": {"title": "Диалог с Claude: перескажи историю подруге",
                   "note": "По желанию — голосом. Скопируй запрос, вставь в Claude и рассказывай свою историю по одной-две фразы.",
                   "prompt": "Давай разыграем разговор на французском (уровень B1-). Ты — моя подруга Léa. Я рассказываю тебе необычную историю, которую услышала по радио. "
                             "Ты удивляешься и задаёшь уточняющие вопросы: что было до этого, кто что сказал, что случилось потом, что я об этом думаю. "
                             "Правила: по одному короткому вопросу за раз. После каждой моей реплики сначала одной строкой по-русски исправь мои ошибки "
                             "(если их нет — напиши «без ошибок»); особенно следи за plus-que-parfait и согласованием времён в косвенной речи (il a dit qu’il était…). "
                             "Через 8 реплик закончи разговор и дай мне по-русски 3 совета. Начни: « Alors, raconte ! Qu’est-ce qui s’est passé ? »"},
    },
    "wrap": {"task": "Доделай недоделанное или перечитай репортаж вслух.",
             "can": ["сказать «то, что»: ce qui / ce que", "сказать «тот, кто»: celui qui, celle que, ceux qui", "выделить главное: ce qui me surprend, c’est…"]},
})

# ================================================================ 03.12 · урок 4.4 · отрицания
DAYS.append({
    "date": "2026-12-03", "type": "учебный", "unit": 4, "lesson": "4.4", "minutes": 210,
    "topic": "Ne… plus, jamais, rien, personne, que",
    "steps": lesson_steps(
        listening={"items": listen("NGFUl2W_XYo", "E07 Les théories du complot", "innerFrench", "33:04",
                                   "1. Слушай первые 15 минут с французскими субтитрами. 2. Запиши 2 теории, о которых говорят, в косвенной речи: « Certains disent que… ». "
                                   "3. Выпиши 3 фразы с отрицаниями (ne… jamais, rien, personne, plus).")},
        course=tv5b1("médias", "Потом перескажи себе новость тремя фразами: что случилось, что было до этого, кто что сказал.")),
    "warmup": [
        G("___ m’intéresse, c’est l’histoire.", "то, что (подлежащее)", "Ce qui"),
        G("Dis-moi ___ tu veux.", "то, что (дополнение)", "ce que"),
        G("Mon vélo et ___ de Paul sont rouges.", "тот (vélo)", "celui"),
        G("Il m’a demandé où j’___ .", "habiter · согласование", "habitais"),
        G("Quand je suis arrivée, tout le monde ___ parti.", "être · plus-que-parfait", "était"),
    ],
    "doc": {
        "title": "Message d’Inès",
        "who": "Письмо Инес другу: она пересказывает историю, услышанную по радио. Это образец текста недели: те же 5 частей. Написано для урока.",
        "pre": C("Инес пишет другу о том, что услышала по радио. Чего ждать?", ["пересказа необычной истории", "жалобы на соседей", "приглашения в кино", "отчёта о работе"]),
        "listen": "Шаг 1. Послушай письмо без текста и ответь на вопросы. Шаг 2. Открой текст и найди 5 частей и все отрицания.",
        "text": "Salut Antoine ! Tu ne vas pas me croire. Hier, à la radio, j’ai entendu une histoire incroyable. Un homme de 80 ans, à Nantes, n’avait plus de nouvelles "
                "de son frère depuis cinquante ans. Ils s’étaient disputés en 1975 et ne s’étaient jamais revus. Personne dans la famille ne savait où vivait le frère. "
                "Un jour, au supermarché, le vieil homme a parlé avec la caissière… et elle lui a dit que son grand-père avait le même nom que lui ! C’était son frère. "
                "Le journaliste a expliqué qu’ils ne se quittaient plus depuis. Moi, je n’ai rien dit pendant cinq minutes : je n’avais jamais entendu une histoire "
                "aussi belle. Ce que je retiens ? Il ne faut jamais perdre espoir. Bises, Inès",
        "ru": "Привет, Антуан! Ты не поверишь. Вчера по радио я услышала невероятную историю. 80-летний мужчина из Нанта пятьдесят лет ничего не знал о своём брате. "
              "Они поссорились в 1975 году и больше ни разу не виделись. Никто в семье не знал, где живёт брат. Однажды в супермаркете старик разговорился с кассиршей… "
              "и она сказала, что у её дедушки такая же фамилия, как у него! Это был его брат. Журналист рассказал, что с тех пор они не расстаются. "
              "А я пять минут ничего не могла сказать: никогда не слышала такой красивой истории. Что я из неё вынесла? Никогда нельзя терять надежду. Целую, Инес",
        "quiz": [
            Q("Depuis combien de temps l’homme n’avait-il plus de nouvelles de son frère ?", ["cinquante ans", "cinq ans", "quinze ans", "un an"]),
            Q("Comment a-t-il retrouvé son frère ?", ["grâce à une caissière", "grâce à la radio", "grâce à la police", "grâce à internet"]),
            Q("Qu’est-ce qu’Inès retient de cette histoire ?", ["il ne faut jamais perdre espoir", "il faut faire ses courses", "les familles se disputent toujours", "la radio exagère"]),
            VF("Les deux frères s’étaient disputés en 1975.", 0),
            VF("Inès a beaucoup parlé après l’histoire.", 1),
            VF("La caissière savait déjà que c’était son grand-oncle.", 2),
        ],
        "hunt": {"q": "Охота на формы: нажми на вторую часть каждого отрицания — plus, jamais, personne, rien. Их 7.", "forms": ["plus", "jamais", "personne", "rien"]},
        "chunks": [["tu ne vas pas me croire", "ты не поверишь"], ["une histoire incroyable", "невероятная история"], ["avoir des nouvelles de quelqu’un", "получать вести от кого-то"],
                   ["se disputer", "поссориться"], ["ils ne se quittent plus", "они больше не расстаются"], ["ce que je retiens", "что я из этого выношу"],
                   ["il ne faut jamais perdre espoir", "никогда нельзя терять надежду"]],
    },
    "observe": {
        "intro": "Отрицания из письма Инес:",
        "table": [["Il n’avait plus de nouvelles.", "ne … plus — больше не"], ["Ils ne s’étaient jamais revus.", "ne … jamais — никогда"],
                  ["Personne ne savait…", "personne ne… — никто (подлежащее)"], ["Je n’ai rien dit.", "ne … rien — ничего"], ["Il n’a qu’un frère.", "ne … que — только"]],
        "qs": [C("В « je n’ai rien dit » rien стоит…", ["перед причастием, как pas", "после причастия"]), G("Je n’ai vu ___ dans la rue.", "никого", "personne")],
        "rule": "Где стоят rien и personne в passé composé? Ответь одной строкой.",
        "model": "Rien, jamais, plus стоят как pas — перед причастием: je n’ai rien vu, je n’ai jamais dit. Personne — после причастия: je n’ai vu personne. "
                 "В начале фразы: Personne ne sait, Rien n’a changé. Ne … que = «только»: je n’ai qu’un frère.",
    },
    "theory": [
        th("Отрицания", "Ne + глагол + второе слово.",
           table=[["ne … plus", "больше не: Je n’habite plus là."], ["ne … jamais", "никогда: Je ne bois jamais de café."], ["ne … rien", "ничего: Je ne vois rien."],
                  ["ne … personne", "никого: Je ne connais personne."], ["ne … que", "только: Je n’ai qu’une sœur."]]),
        th("В passé composé", "Plus, jamais, rien — перед причастием. Personne — после причастия.",
           exs=[["Je n’ai rien compris.", "Я ничего не поняла."], ["Je n’ai jamais vu ça.", "Никогда такого не видела."], ["Je n’ai vu personne.", "Я никого не видела."]]),
        th("Как подлежащее", "Personne и rien могут начинать фразу: personne ne…, rien ne… — без pas.",
           exs=[["Personne n’est venu.", "Никто не пришёл."], ["Rien n’a changé.", "Ничего не изменилось."]]),
        th("Двойное отрицание — норма", "Как в русском «никогда никому ничего»: Je ne dis jamais rien à personne. Но pas с ними не ставится: не « je ne vois pas personne »."),
    ],
    "topics": [topic("t-neg", "Отрицания",
                     ("Je n’ai … compris.", ["rien", "personne", "pas rien"]),
                     ("Je n’ai vu … .", ["personne", "rien", "jamais"]),
                     ("… n’est venu.", ["Personne", "Rien", "Pas"]))],
    "exercises": [
        Q("Il n’habite ___ ici, il a déménagé.", ["plus", "jamais", "rien", "personne"]),
        Q("Je n’ai ___ compris, tu peux répéter ?", ["rien", "personne", "plus que", "que"]),
        Q("Je ne connais ___ dans cette ville.", ["personne", "rien", "jamais", "pas personne"]),
        G("___ n’a répondu au téléphone.", "никто", "Personne"),
        G("Je n’ai vu ___ .", "никого", "personne"),
        G("Elle ne mange ___ de viande.", "никогда", "jamais"),
        G("Il n’a ___ dix euros sur lui.", "только", "que"),
        G("___ n’a changé depuis ton départ.", "ничего", "Rien"),
        L("Je n’ai rien entendu.", ["je n’ai rien entendu", "je n’ai pas entendu", "je n’ai jamais entendu"], 0),
        T("Я больше там не живу.", "Je n’habite plus là.", "Je n’habite plus là-bas.", "Je n’y habite plus.", "Je ne vis plus là.", "Je ne vis plus là-bas."),
        T("Никто ничего не сказал.", "Personne n’a rien dit."),
        O("Собери: «Я никогда не видела такой истории»", ["Je", "n’ai", "jamais", "vu", "une histoire pareille"], "Je n’ai jamais vu une histoire pareille."),
        Q("TCF · Désolée, il ne reste ___ une place pour ce soir.", ["qu’", "rien", "plus", "personne"]),
        P(5, "Что ты думаешь об истории? Фраза с ne … jamais / plus / rien.", "Je n’avais jamais entendu une histoire pareille",
          r"\b(jamais|plus|rien|personne)\b", "ne … jamais / plus / rien / personne", words=(5, 14)),
        P(4, "Что сказал журналист или свидетель — с отрицанием в косвенной речи.", "Le journaliste a dit que personne ne connaissait cet homme",
          r"\bqu.*\b(jamais|plus|rien|personne)\b", "que + отрицание: …qu’il n’avait rien vu", words=(6, 16)),
    ],
    "sprint": [
        Q("Je ne fume ___ depuis un an.", ["plus", "jamais", "rien", "personne"]),
        Q("Il n’a ___ mangé depuis ce matin.", ["rien", "personne", "que", "pas rien"]),
        Q("Je n’ai vu ___ à la réunion.", ["personne", "rien", "jamais", "nul"]),
        Q("___ ne m’a appelée.", ["Personne", "Rien", "Jamais", "Pas"]),
        Q("Je n’ai ___ cinq minutes, fais vite !", ["que", "rien", "personne", "aucun"]),
        Q("Tu es déjà allée en Chine ? — Non, ___ .", ["jamais", "rien", "personne", "plus rien"]),
        Q("___ que j’aime ici, c’est le marché.", ["Ce", "Celui", "Ceux", "Qui"]),
        Q("Il m’a demandé ce que je ___ .", ["voulais", "voulais-je", "est-ce que je voulais", "que je voulais"]),
        Q("Elle a dit qu’elle ___ demain.", ["viendrait", "viendra-t-elle", "venait-elle", "viendrais"]),
        Q("Le gâteau ? Je l’avais ___ pour toi.", ["fait", "faite", "faits", "faire"]),
    ],
    "wtext": {
        "intro": "Разбор образца: так Инес пишет часть 2. Замени подчёркнутые детали своими — из своей истории.",
        "model": "Un homme de 80 ans [n’avait plus de nouvelles de son frère] depuis cinquante ans. Ils [s’étaient disputés en 1975]. "
                 "[Personne dans la famille ne savait où vivait le frère].",
        "micro": [
            P(2, "Детали 1–2: что было до события в твоей истории — plus-que-parfait с ne … plus / jamais.", "La femme n’avait jamais retrouvé son sac",
              r"\b(n'avais|n'avait|n'avaient|n'étais|n'était|n'étaient) (plus|jamais|rien|pas)\b", "n’avait jamais / plus + причастие", words=(5, 14)),
            P(1, "Начало письма другу: обращение и фраза, которая интригует.", "Salut Marc ! Tu ne vas pas me croire", r"^(salut|bonjour|cher|chère|coucou)\b",
              "обращение: Salut… / Cher… / Chère…", words=(4, 12)),
        ],
    },
    "wrap": {"task": "Доделай недоделанное или перечитай письмо Инес вслух.",
             "can": ["сказать «больше не, никогда, ничего, никого, только»", "поставить rien и personne в passé composé", "начать фразу с Personne ne… / Rien ne…"]},
})

# ================================================================ 04.12 · урок 4.5 · TCF-день
DAYS.append({
    "date": "2026-12-04", "type": "учебный", "unit": 4, "lesson": "4.5", "minutes": 210,
    "topic": "TCF-день: серия № 15 и итог недели",
    "steps": tcf_day_steps(15, tv5b1("société", "Выпиши 3 фразы, которые можно пересказать в косвенной речи."),
                           listen("DDZyMo_Yx7c", "Men in France : Have They Changed? | Easy French 237", "Easy French", "7:22",
                                  "1. Посмотри с французскими субтитрами: запиши 3 вещи, которые изменились, — по-французски, с ne … plus или avant / maintenant. "
                                  "2. Перескажи письменно мнение одного человека: « Il a dit que… ». 3. Shadowing: повтори вслух 5 фраз.")),
    "warmup": [
        G("Il n’habite ___ ici.", "больше не", "plus"),
        G("Je n’ai vu ___ .", "никого", "personne"),
        G("___ n’a changé.", "ничего", "Rien"),
        G("Elle a dit qu’elle ___ en retard.", "être · будущее в прошлом", "serait"),
        G("C’est ___ que je préfère, ce film.", "тот (film)", "celui"),
    ],
    "exercises": [
        Q("Quand je suis arrivée, la réunion ___ commencé.", ["avait", "était", "a", "aurait"]),
        Q("Il m’a demandé ___ j’habitais.", ["où", "que", "ce que", "qu’est-ce que"]),
        G("« Je suis prête. » → Elle a dit qu’elle ___ prête.", "согласование времён", "était"),
        G("« Tu as faim ? » → Il m’a demandé ___ j’avais faim.", "вопрос «да / нет»", "si"),
        G("« Je viendrai. » → Il a dit qu’il ___ .", "futur → conditionnel", "viendrait"),
        G("___ que je préfère, c’est le printemps.", "то, что", "Ce"),
        G("Cette maison ? C’est ___ où j’ai grandi.", "та (maison)", "celle"),
        G("Je n’ai ___ compris.", "ничего", "rien"),
        G("___ n’est venu.", "никто", "Personne"),
        T("Она сказала, что уже видела этот фильм.", "Elle a dit qu’elle avait déjà vu ce film.", "Elle m’a dit qu’elle avait déjà vu ce film.", "Elle a dit qu’elle avait déjà vu le film."),
        D("Il m’a expliqué qu’il n’avait jamais vu une chose pareille."),
        O("Собери: «Те, кто пришёл, ничего не видели»", ["Ceux", "qui", "sont venus", "n’ont", "rien", "vu"], "Ceux qui sont venus n’ont rien vu."),
    ],
    "sprint": [
        Q("Elle ___ déjà partie quand je suis arrivée.", ["était", "avait", "est", "serait"]),
        Q("Il a dit qu’il ___ malade.", ["était", "est-il", "soit", "serais"]),
        Q("Je lui ai demandé ___ elle faisait.", ["ce qu’", "qu’est-ce qu’", "que", "si"]),
        Q("___ veut venir doit s’inscrire.", ["Celui qui", "Ce qui", "Ce que", "Qui que"]),
        Q("Je ne vois ___ .", ["personne", "pas personne", "quelqu’un", "aucun"]),
        Q("Il n’y a ___ de pain, il faut en acheter.", ["plus", "que", "personne", "rien"]),
        Q("C’est la ville ___ je rêve.", ["dont", "que", "où", "qui"]),
        Q("Je travaille ___ que toi.", ["autant", "autant de", "aussi de", "même"]),
        Q("Si tu ___ fatiguée, reste à la maison.", ["es", "seras", "serais", "étais"]),
        Q("Demain, il ___ froid.", ["fera", "ferait", "faisait", "a fait"]),
    ],
    "wtext": {
        "intro": "Перед субботой: вывод письма.",
        "micro": [P(5, "Микрозадание: что ты из этой истории вынесла? Ce que je retiens, c’est que… / Ce qui me touche, c’est…",
                    "Ce que je retiens, c’est que les gens sont souvent gentils", r"^ce (que|qui|qu')", "начало: Ce que je retiens… / Ce qui me touche…", words=(8, 18))],
    },
    "wrap": {"task": "Доделай недоделанное. Вопросы серии, где ошиблась, — в карточки.",
             "can": ["сделать «структуры языка» и чтение TCF на время", "разобрать свои ошибки и превратить их в карточки"]},
})

# ================================================================ 05.12 · урок 4.6 · финал юнита
PARURE_1 = {
    "gloss": [["une parure", "украшение, гарнитур"], ["un commis", "мелкий служащий, клерк"], ["le ministère de l’Instruction publique", "министерство народного просвещения"],
              ["une invitation", "приглашение"], ["un bal", "бал"], ["une toilette", "наряд, платье"], ["une rivière de diamants", "бриллиантовое колье"],
              ["prêter", "одолжить (кому-то)"], ["emprunter", "взять взаймы"], ["la misère", "бедность"], ["désespéré", "в отчаянии"], ["un fiacre", "фиакр, наёмный экипаж"]],
    "quiz": [
        C("Кем был муж Матильды?", ["мелким служащим в министерстве", "богатым банкиром", "художником"]),
        C("Почему Матильда расстроилась из-за приглашения на бал?", ["ей нечего было надеть", "она не любила балы", "муж не хотел идти"]),
        C("Сколько стоило новое платье?", ["четыреста франков", "сорок франков", "тридцать шесть тысяч франков"]),
        C("У кого Матильда одолжила украшение?", ["у подруги, госпожи Форестье", "у сестры", "у соседки"]),
        C("Как прошёл для неё бал?", ["это был её триумф, все хотели с ней танцевать", "ей было скучно", "она там никого не знала"]),
        C("Что она обнаружила дома после бала?", ["ожерелья больше нет на шее", "платье порвано", "муж потерял ключи"]),
    ],
}

DAYS.append({
    "date": "2026-12-05", "type": "финал", "unit": 4, "lesson": "4.6", "minutes": 120,
    "topic": "Финал юнита: письмо другу, Мопассан, Lupin",
    "steps": final_steps("120–150",
                         dict({"title": "Maupassant, « La Parure » (1)", "book": "Мопассан, « La Parure »", "part": "первая половина рассказа — до потери ожерелья",
                               "url": PARURE, "label": "Открыть текст (Wikisource)",
                               "task": "Le Petit Prince закончился — теперь короткий рассказ Мопассана, уровень B1+. Читай до момента, когда Матильда после бала "
                                       "обнаруживает, что ожерелья нет. Не останавливайся на каждом слове: нажимай только те, без которых теряется смысл. "
                                       "В рассказе много plus-que-parfait — отметь для себя 3."}, **PARURE_1),
                         4, "Лови пересказы и прошлое в прошлом: il a dit que…, elle m’a demandé si…, avait / était + причастие — выпиши 5 фраз в поле ниже."),
    "wtext": {
        "intro": "Сайт собрал твои куски за неделю в черновик. Доведи письмо до 120–150 слов: обращение, история по порядку, кто что сказал, твоё мнение и прощание. "
                 "Потом скопируй запрос для Claude, исправь 3 места, которые он отметит, и прочитай текст вслух.",
        "checklist": ["обращение и интрига: Salut… ! Tu ne vas pas me croire…", "контекст: где, когда, кто", "что было до этого: минимум 2 plus-que-parfait",
                      "событие: фон (imparfait) и события (passé composé)", "кто что сказал: 2 фразы косвенной речи со сдвигом времён",
                      "ce qui / ce que или celui qui хотя бы раз", "твоё мнение и 2 отрицания: ne… jamais, personne…", "прощание: Bises / À bientôt + имя", "от 120 до 150 слов"],
    },
    "wrap": {"task": "Итог юнита. Отметь, что получается. Что не получается — повторится спиралью в следующих юнитах.",
             "unit": True, "can": ["прочитать своё письмо вслух без запинок"]},
})

# Перевод фразы после ответа (разминка, упражнения, спринт); ключ — full_sentence() из sentences.py.
TR = {
    "Tu as écrit à tes parents ? — Oui, je leur ai écrit.": "Ты написала родителям? — Да, написала.",
    "C’est le projet dont je t’ai parlé.": "Это проект, о котором я тебе рассказывала.",
    "Mon bureau est plus petit que le tien.": "Мой кабинет меньше твоего.",
    "Avant, je vivais à Moscou.": "Раньше я жила в Москве.",
    "Quand je suis arrivée, le film avait déjà commencé.": "Когда я пришла, фильм уже начался.",
    "Elle était fatiguée parce qu’elle avait mal dormi.": "Она была уставшей, потому что плохо спала.",
    "Nous étions partis avant la pluie.": "Мы ушли до дождя.",
    "Il m’a rendu le livre que je lui avais prêté.": "Он вернул мне книгу, которую я ему одалживала.",
    "Quand la police est arrivée, les voleurs étaient partis.": "Когда приехала полиция, воры уже скрылись.",
    "J’avais oublié mes clés.": "Я забыла ключи.",
    "Elle était déjà partie.": "Она уже ушла.",
    "Il était déjà parti quand j’ai appelé.": "Он уже ушёл, когда я позвонила.",
    "Elle n’a pas reconnu la ville : tout avait changé depuis son départ.": "Она не узнала город: с её отъезда всё изменилось.",
    "Quand je suis arrivée, il était déjà parti.": "Когда я пришла, он уже ушёл.",
    "Elle a perdu le collier qu’on lui avait offert.": "Она потеряла ожерелье, которое ей подарили.",
    "Le jour de l’examen, j’étais calme parce que j’avais beaucoup travaillé.": "В день экзамена я была спокойна, потому что много занималась.",
    "Ils sont arrivés en retard : ils avaient raté le bus.": "Они опоздали: они пропустили автобус.",
    "La police a retrouvé la voiture qu’on lui avait volée.": "Полиция нашла машину, которую у него украли.",
    "Quand nous sommes sortis, il avait arrêté de pleuvoir.": "Когда мы вышли, дождь уже кончился.",
    "Elle était partie avant la fin du film.": "Она ушла до конца фильма.",
    "Si j’avais le temps, je sortirais plus souvent.": "Если бы у меня было время, я бы чаще выходила из дома.",
    "C’est la meilleure solution que j’ai trouvée.": "Это лучшее решение, которое я нашла.",
    "Les clients ? Je leur ai répondu hier.": "Клиенты? Я ответила им вчера.",
    "Quand je suis arrivée, le film avait commencé.": "Когда я пришла, фильм уже начался.",
    "Elle était partie avant moi.": "Она ушла раньше меня.",
    "J’ai retrouvé les clés que j’avais perdues.": "Я нашла ключи, которые потеряла.",
    "Nous avions déjà dîné.": "Мы уже поужинали.",
    "Il m’a dit qu’il viendrait.": "Он сказал мне, что придёт.",
    "Il a expliqué qu’il avait perdu ses clés.": "Он объяснил, что потерял ключи.",
    "Le ministre a annoncé que les prix baisseraient en janvier.": "Министр объявил, что в январе цены снизятся.",
    "Il a dit qu’il était fatigué.": "Он сказал, что устал.",
    "Elle m’a demandé si j’avais faim.": "Она спросила меня, голодна ли я.",
    "Ils ont annoncé qu’ils se marieraient le mois suivant.": "Они объявили, что поженятся в следующем месяце.",
    "Il m’a demandé ce que je faisais.": "Он спросил меня, что я делаю.",
    "Elle a expliqué qu’elle avait raté son train.": "Она объяснила, что опоздала на поезд.",
    "Je lui ai demandé où il habitait.": "Я спросила его, где он живёт.",
    "Elle a promis qu’elle m’appellerait.": "Она пообещала, что позвонит мне.",
    "Quand je suis arrivée, ils avaient déjà mangé.": "Когда я пришла, они уже поели.",
    "À cause de la grève, il n’y a pas de bus.": "Из-за забастовки автобусов нет.",
    "Ma voiture est vieille, mais la tienne est neuve.": "Моя машина старая, а твоя новая.",
    "Quand je suis arrivée, le train était parti.": "Когда я пришла, поезд уже ушёл.",
    "Ce qui m’intéresse, c’est la musique.": "Что меня интересует, так это музыка.",
    "Je ne comprends pas ce que tu dis.": "Я не понимаю, что ты говоришь.",
    "Mon téléphone est vieux, celui de ma sœur est neuf.": "Мой телефон старый, а у сестры — новый.",
    "Celui qui arrive en retard paie le café !": "Кто опоздает, тот платит за кофе!",
    "Cette robe ? C’est celle que j’ai achetée à Paris.": "Это платье? Это то, которое я купила в Париже.",
    "Ceux qui veulent venir sont les bienvenus.": "Те, кто хочет прийти, — добро пожаловать.",
    "Dis-moi ce qui se passe.": "Скажи мне, что происходит.",
    "Prends ce que tu veux.": "Бери что хочешь.",
    "Ce qui compte, c’est la santé.": "Главное — здоровье.",
    "Il a demandé ce qui s’était passé.": "Он спросил, что случилось.",
    "Parmi tous les candidats, ceux qui ont réussi recevront un mail.": "Из всех кандидатов те, кто сдал, получат письмо.",
    "Ce qui me plaît ici, c’est le calme.": "Что мне здесь нравится, так это тишина.",
    "Je sais ce que tu penses.": "Я знаю, что ты думаешь.",
    "Ta valise est lourde, la mienne est légère.": "Твой чемодан тяжёлый, а мой лёгкий.",
    "De tous mes collègues, Paul est celui que je préfère.": "Из всех моих коллег больше всего мне нравится Поль.",
    "Elle m’a demandé ce qui s’était passé.": "Она спросила меня, что случилось.",
    "Ces chaussures ? Ce sont celles de ma sœur.": "Эти туфли? Это туфли моей сестры.",
    "Il a dit qu’il serait en retard.": "Он сказал, что опоздает.",
    "Elle m’a demandé si j’étais libre.": "Она спросила меня, свободна ли я.",
    "Quand je suis rentrée, mon frère avait tout mangé !": "Когда я вернулась, брат всё съел!",
    "Grâce à mes amis, j’ai trouvé un appartement.": "Благодаря друзьям я нашла квартиру.",
    "Ce qui m’intéresse, c’est l’histoire.": "Что меня интересует, так это история.",
    "Dis-moi ce que tu veux.": "Скажи мне, чего ты хочешь.",
    "Mon vélo et celui de Paul sont rouges.": "Мой велосипед и велосипед Поля — красные.",
    "Il m’a demandé où j’habitais.": "Он спросил меня, где я живу.",
    "Quand je suis arrivée, tout le monde était parti.": "Когда я пришла, все уже ушли.",
    "Il n’habite plus ici, il a déménagé.": "Он здесь больше не живёт, он переехал.",
    "Je n’ai rien compris, tu peux répéter ?": "Я ничего не поняла, можешь повторить?",
    "Je ne connais personne dans cette ville.": "Я никого не знаю в этом городе.",
    "Personne n’a répondu au téléphone.": "Никто не ответил на звонок.",
    "Je n’ai vu personne.": "Я никого не видела.",
    "Elle ne mange jamais de viande.": "Она никогда не ест мяса.",
    "Il n’a que dix euros sur lui.": "У него с собой всего десять евро.",
    "Rien n’a changé depuis ton départ.": "С твоего отъезда ничего не изменилось.",
    "Je n’ai rien entendu.": "Я ничего не слышала.",
    "Je n’ai jamais vu une histoire pareille.": "Я никогда не видела такой истории.",
    "Désolée, il ne reste qu’une place pour ce soir.": "Простите, на сегодня осталось только одно место.",
    "Je ne fume plus depuis un an.": "Я не курю уже год.",
    "Il n’a rien mangé depuis ce matin.": "Он ничего не ел с утра.",
    "Je n’ai vu personne à la réunion.": "На совещании я никого не видела.",
    "Personne ne m’a appelée.": "Мне никто не звонил.",
    "Je n’ai que cinq minutes, fais vite !": "У меня всего пять минут, давай быстрее!",
    "Tu es déjà allée en Chine ? — Non, jamais.": "Ты уже была в Китае? — Нет, ни разу.",
    "Ce que j’aime ici, c’est le marché.": "Что мне здесь нравится, так это рынок.",
    "Il m’a demandé ce que je voulais.": "Он спросил меня, чего я хочу.",
    "Elle a dit qu’elle viendrait demain.": "Она сказала, что придёт завтра.",
    "Le gâteau ? Je l’avais fait pour toi.": "Торт? Я испекла его для тебя.",
    "Il n’habite plus ici.": "Он здесь больше не живёт.",
    "Rien n’a changé.": "Ничего не изменилось.",
    "Elle a dit qu’elle serait en retard.": "Она сказала, что опоздает.",
    "C’est celui que je préfère, ce film.": "Этот фильм — мой любимый.",
    "Quand je suis arrivée, la réunion avait commencé.": "Когда я пришла, совещание уже началось.",
    "Ce que je préfère, c’est le printemps.": "Больше всего я люблю весну.",
    "Cette maison ? C’est celle où j’ai grandi.": "Этот дом? Это тот, где я выросла.",
    "Je n’ai rien compris.": "Я ничего не поняла.",
    "Personne n’est venu.": "Никто не пришёл.",
    "Il m’a expliqué qu’il n’avait jamais vu une chose pareille.": "Он объяснил мне, что никогда не видел ничего подобного.",
    "Ceux qui sont venus n’ont rien vu.": "Те, кто пришёл, ничего не видели.",
    "Elle était déjà partie quand je suis arrivée.": "Она уже ушла, когда я пришла.",
    "Il a dit qu’il était malade.": "Он сказал, что болен.",
    "Je lui ai demandé ce qu’elle faisait.": "Я спросила её, что она делает.",
    "Celui qui veut venir doit s’inscrire.": "Кто хочет прийти, должен записаться.",
    "Je ne vois personne.": "Я никого не вижу.",
    "Il n’y a plus de pain, il faut en acheter.": "Хлеба больше нет, надо купить.",
    "C’est la ville dont je rêve.": "Это город моей мечты.",
    "Je travaille autant que toi.": "Я работаю столько же, сколько ты.",
    "Si tu es fatiguée, reste à la maison.": "Если устала, останься дома.",
    "Demain, il fera froid.": "Завтра будет холодно.",
}
