# -*- coding: utf-8 -*-
"""Декабрь, недели 4–5: юнит 7 « Faits divers » (21–26.12), повторение 28.12 и симуляция TCF #4 30.12.

Тексты (велосипед и Instagram, студент и Сена, кража Джоконды 1911 года, кабан в булочной) написаны для уроков;
факты о Джоконде — общеизвестные. Видео, RFI и Wikisource проверены 08.12.2026. Идентификаторы — ключи прогресса: только дописывать в конец.
"""
from units_common import (W, VF, P, Q, lesson_steps, listen, rfi, tv5b1, tcf_day_steps, final_steps, sunday,  # noqa: F401
                          SIM, FENEON, C, L, G, J, O, D, T, M, th, topic)

UNIT = {
    "id": 7, "name": "Faits divers",
    "situation": "Новости и происшествия: рассказать о событии, как журналист, — что произошло, кто что видел, чем всё кончилось.",
    "can": [
        "рассказать о событии в пассиве: le vélo a été retrouvé, la rue sera fermée",
        "сказать, как и когда что-то случилось, с gérondif: en traversant la rue",
        "написать заголовок без глагола: Fermeture de l’usine, Vol au Louvre",
        "узнать passé simple в книгах и старых газетах: il fut, elle prit",
        "написать заметку для местной газеты на 120–150 слов — письменное задание 2 формата TCF",
    ],
    "task": "Un événement étonnant s’est produit dans votre quartier. Vous écrivez un article pour le journal local : racontez ce qui s’est passé, "
            "rapportez ce que les témoins ont dit et expliquez les conséquences. (120–150 mots)",
    "min": 120, "max": 150, "tcf": 2, "level": "B1+, цель — B2",
    "grammar": "пассив (être + причастие, par / de), gérondif (en + -ant), participe présent, заголовки без глагола (номинализация), passé simple (узнавать), косвенная речь",
    "parts": [
        {"n": 1, "fr": "L’essentiel", "ru": "заголовок и первая фраза: что, где, когда"},
        {"n": 2, "fr": "Les faits", "ru": "что произошло по порядку"},
        {"n": 3, "fr": "Les témoins", "ru": "кто что видел и сказал"},
        {"n": 4, "fr": "Les conséquences", "ru": "чем всё кончилось"},
        {"n": 5, "fr": "Et maintenant ?", "ru": "что будет дальше"},
    ],
}

DAYS = [sunday("2026-12-20")]

# ================================================================ 21.12 · урок 7.1 · пассив
DAYS.append({
    "date": "2026-12-21", "type": "учебный", "unit": 7, "lesson": "7.1", "minutes": 210, "unitStart": True,
    "topic": "Пассив: le vélo a été retrouvé",
    "steps": lesson_steps(
        listening={"items": listen("ZpzeOhRIhi0", "How Do French People Celebrate Christmas? | Easy French 94", "Easy French", "8:00",
                                   "1. Посмотри с французскими субтитрами: как празднуют Рождество 4 человека? Запиши по 2–4 слова на каждого. "
                                   "2. Выпиши 2 фразы с on (on mange, on offre…) и перепиши одну в пассиве. "
                                   "3. По желанию: расскажи вслух, как празднуют Новый год в твоей семье.")},
        course=tv5b1("médias", "Потом выпиши из видео одну фразу в пассиве (est / a été + причастие) или с on.")),
    "warmup": [
        G("Il faut que tu ___ patiente.", "être · subjonctif", "sois"),
        G("Je voudrais que vous ___ venir.", "pouvoir · subjonctif", "puissiez"),
        G("Je pense qu’il ___ raison.", "avoir · индикатив", "a"),
        G("N’oublie pas ___ fermer la porte.", "oublier + ?", "de"),
        G("Je t’explique pour que tu ___ .", "comprendre · subjonctif", "comprennes"),
    ],
    "doc": {
        "title": "Volé il y a trois ans, son vélo est retrouvé grâce à Instagram",
        "who": "Заметка из местной газеты. Написана для урока: почти все факты — в пассиве.",
        "pre": C("Заголовок: « Volé il y a trois ans, son vélo est retrouvé grâce à Instagram ». Что случилось?", ["нашли украденный велосипед", "украли велосипед в Instagram", "продали велосипед", "открыли велопрокат"]),
        "listen": "Шаг 1. Послушай заметку без текста и ответь на вопросы TCF. Шаг 2. Открой текст и найди все пассивные конструкции.",
        "text": "Lyon. Le vélo de Marc Dubois avait été volé en 2023 devant la gare Part-Dieu. Trois ans plus tard, il a été retrouvé… grâce à Instagram ! Samedi dernier, "
                "une photo a été publiée par une jeune femme qui vendait « un vieux vélo rouge ». Marc a tout de suite reconnu son vélo : il avait été peint par son "
                "grand-père. La police a été prévenue et la vendeuse a été interrogée. Elle l’avait acheté sur un marché, sans savoir qu’il était volé. Le vélo a été "
                "rendu à son propriétaire lundi. « Je suis tellement heureux ! Ce vélo est un souvenir de mon grand-père », a déclaré Marc. Le voleur, lui, n’a pas été retrouvé.",
        "ru": "Лион. Велосипед Марка Дюбуа украли в 2023 году у вокзала Пар-Дьё. Три года спустя его нашли… благодаря Instagram! В прошлую субботу молодая женщина "
              "опубликовала фото: она продавала «старый красный велосипед». Марк сразу узнал свой велосипед: его покрасил его дедушка. Сообщили в полицию, продавщицу допросили. "
              "Она купила велосипед на рынке, не зная, что он краденый. В понедельник велосипед вернули владельцу. «Я так счастлив! Этот велосипед — память о дедушке», — "
              "заявил Марк. А вора так и не нашли.",
        "quiz": [
            Q("Où le vélo avait-il été volé ?", ["devant la gare Part-Dieu", "sur un marché", "devant chez Marc", "chez son grand-père"]),
            Q("Comment Marc a-t-il reconnu son vélo ?", ["il avait été peint par son grand-père", "il avait un numéro", "il était neuf", "la vendeuse le connaissait"]),
            Q("Où la vendeuse avait-elle acheté le vélo ?", ["sur un marché", "sur Instagram", "dans un magasin", "à la police"]),
            VF("Le voleur a été arrêté.", 1),
            VF("Le vélo a été rendu à Marc lundi.", 0),
            VF("Marc habite à Lyon depuis dix ans.", 2),
        ],
        "hunt": {"q": "Охота на формы: нажми на причастие в каждой пассивной конструкции (été + причастие, était + причастие). Их 9.",
                 "forms": ["volé", "retrouvé", "publiée", "peint", "prévenue", "interrogée", "rendu"]},
        "chunks": [["grâce à", "благодаря"], ["tout de suite", "сразу"], ["reconnaître", "узнать"], ["prévenir la police", "сообщить в полицию"],
                   ["sans savoir que", "не зная, что"], ["le propriétaire", "владелец"], ["un souvenir", "память, сувенир"]],
    },
    "observe": {
        "intro": "Пассив в заметке:",
        "table": [["Le vélo avait été volé en 2023.", "кто украл — неизвестно и неважно"], ["Une photo a été publiée par une jeune femme.", "кто сделал — после par"],
                  ["La vendeuse a été interrogée.", "причастие согласуется: vendeuse → interrogée"], ["Le vélo a été rendu lundi.", "= On a rendu le vélo lundi."]],
        "qs": [dict(C("« La vendeuse a été interrogée » — кто кого допросил?", ["полиция — продавщицу", "продавщица — полицию"]), fixed=True),
               G("Les voleurs ont été ___ par la police.", "arrêter · причастие", "arrêtés")],
        "rule": "Как образуется пассив и как сказать, кто сделал действие? Ответь одной строкой.",
        "model": "Être в нужном времени + причастие, которое согласуется с подлежащим: la voiture a été volée. Время показывает être: est volé (сейчас), "
                 "a été volé (passé composé), avait été volé (plus-que-parfait), sera volé (futur). Кто сделал — par (иногда de с чувствами: aimé de tous). "
                 "В разговоре чаще говорят on: on a volé la voiture.",
    },
    "theory": [
        th("Форма", "Être + причастие. Причастие согласуется с подлежащим, как прилагательное.",
           table=[["La porte est fermée.", "présent"], ["La porte a été fermée.", "passé composé"], ["La porte avait été fermée.", "plus-que-parfait"],
                  ["La porte sera fermée.", "futur"]]),
        th("Par и de", "Кто сделал — par: le voleur a été arrêté par la police. С глаголами чувств и состояния — de: elle est aimée de tous, la ville est entourée de montagnes."),
        th("Пассив и on", "В разговоре вместо пассива — on: on a retrouvé le vélo = le vélo a été retrouvé. В газете и в TCF — пассив."),
        th("Ловушка", "« Il a été » — это passé composé глагола être, а « il a été volé » — пассив. Смотри, есть ли после été причастие."),
    ],
    "topics": [topic("t-passif", "Пассив",
                     ("La voiture … volée hier.", ["a été", "a", "est été"]),
                     ("Le voleur a été arrêté … la police.", ["par", "de", "avec"]),
                     ("Les résultats seront … demain.", ["publiés", "publié", "publier"]))],
    "exercises": [
        C("Le voleur a été arrêté ___ la police.", ["par", "de", "avec"]),
        G("La voiture ___ volée hier soir.", "être · passé composé", "a été"),
        G("Les résultats seront ___ demain.", "publier · причастие", "publiés"),
        G("Cette maison a été ___ en 1900.", "construire · причастие", "construite"),
        G("Les enfants ont été ___ par les pompiers.", "sauver · причастие", "sauvés"),
        G("Le musée ___ fermé le lundi.", "être · présent", "est"),
        G("Ce professeur est aimé ___ ses élèves.", "чувство → de", "de"),
        L("La porte a été ouverte.", ["la porte a été ouverte", "la porte était ouverte", "la porte sera ouverte"], 0),
        T("Машину нашли вчера.", "La voiture a été retrouvée hier.", "On a retrouvé la voiture hier."),
        T("Письмо написала моя бабушка (в пассиве).", "La lettre a été écrite par ma grand-mère."),
        M("Соедини", [["La police arrête le voleur.", "Le voleur est arrêté par la police."], ["La police a arrêté le voleur.", "Le voleur a été arrêté par la police."],
                      ["La police arrêtera le voleur.", "Le voleur sera arrêté par la police."], ["On a arrêté le voleur.", "Le voleur a été arrêté."]]),
        O("Собери: «Мост будет открыт в июне»", ["Le pont", "sera", "ouvert", "en juin"], "Le pont sera ouvert en juin."),
        Q("TCF · Les nouvelles mesures ___ par le gouvernement la semaine dernière.", ["ont été annoncées", "ont annoncé", "sont annoncés", "avaient annoncées"]),
        P(1, "Главное о событии одной фразой в пассиве: что случилось, где, когда.", "Samedi soir, un vélo a été volé devant la gare",
          r"\bété " + W, "a été + причастие", words=(6, 16)),
        P(2, "Что было потом: ещё один факт в пассиве с par.", "Le voleur a été arrêté par la police deux heures plus tard",
          r"\bété " + W + r" .*\bpar\b", "a été + причастие + par", words=(6, 18)),
    ],
    "sprint": [
        Q("Le pont ___ en 1950.", ["a été construit", "a construit", "est construite", "avait construit"]),
        Q("Les voleurs ont été arrêtés ___ la police.", ["par", "de", "avec", "pour"]),
        Q("Cette chanteuse est connue ___ tout le monde.", ["de", "par", "à", "pour"]),
        Q("La lettre sera ___ demain.", ["envoyée", "envoyé", "envoyer", "envoyait"]),
        Q("Les fenêtres ___ cassées pendant la nuit.", ["ont été", "ont", "sont été", "avaient"]),
        Q("La décision ___ annoncée la semaine prochaine.", ["sera", "a été", "était", "avait été"]),
        Q("Il faut que tu ___ prudente.", ["sois", "es", "seras", "serais"]),
        Q("Je ne pense pas qu’elle ___ raison.", ["ait", "a", "aura", "avait"]),
        Q("Je t’aiderai ___ porter ta valise.", ["à", "de", "pour", "en"]),
        Q("Si j’avais su, je ne ___ pas venue.", ["serais", "aurais", "étais", "suis"]),
    ],
    "wtext": {
        "intro": "Новый юнит — новый текст: заметка для местной газеты о необычном событии в твоём районе (событие можно придумать). Задание 2 TCF, 120–150 слов.",
        "micro": [P(3, "Микрозадание: что сказал свидетель? « … », a raconté un voisin / Un témoin a expliqué que…", "« J’ai entendu un grand bruit », a raconté une voisine",
                    r"\b(a|ont) (raconté|expliqué|déclaré|dit|affirmé|précisé)\b", "a raconté / a expliqué / a déclaré", words=(6, 18))],
    },
    "wrap": {"task": "Доделай недоделанное или перечитай заметку о велосипеде вслух.",
             "can": ["образовать пассив в разных временах: est / a été / sera + причастие", "сказать, кто сделал: par, с чувствами — de", "заменить пассив на on и обратно"]},
})

# ================================================================ 22.12 · урок 7.2 · gérondif и participe présent
DAYS.append({
    "date": "2026-12-22", "type": "учебный", "unit": 7, "lesson": "7.2", "minutes": 210,
    "topic": "Gérondif: en traversant le pont",
    "steps": lesson_steps(
        listening={"items": listen("huHOiKdnYms", "What Do the French Eat at Christmas ? | Easy French 143", "Easy French", "7:57",
                                   "1. Посмотри с французскими субтитрами: что едят французы на Рождество? Запиши 5 блюд. "
                                   "2. Выпиши 2 фразы, где объясняют, как готовят или как празднуют. "
                                   "3. По желанию: расскажи вслух, что едят на праздник в твоей семье.")},
        course=tv5b1("vie", "Потом опиши одно действие из видео с gérondif: en…")),
    "warmup": [
        G("La voiture a ___ volée hier.", "être · причастие", "été"),
        G("Le voleur a été arrêté ___ la police.", "кем", "par"),
        G("Les résultats ___ publiés demain.", "être · futur", "seront"),
        G("Il faut que tu ___ tes devoirs.", "faire · subjonctif", "fasses"),
        G("Je ne pense pas que ce ___ vrai.", "être · subjonctif", "soit"),
    ],
    "doc": {
        "title": "En sautant dans la Seine, un étudiant sauve un enfant",
        "who": "Заметка из газеты. Написана для урока: «как» и «когда» в ней — через формы на -ant.",
        "pre": C("Заголовок: « En sautant dans la Seine, un étudiant sauve un enfant ». Что случилось?", ["студент спас ребёнка из реки", "студент упал в Сену", "ребёнок спас студента", "в Сене соревнования"]),
        "listen": "Шаг 1. Послушай без текста и ответь на вопросы. Шаг 2. Открой текст и найди все формы на -ant.",
        "text": "Paris. Mardi après-midi, un enfant de six ans est tombé dans la Seine en jouant sur le quai. Un étudiant qui passait par là a sauté dans l’eau sans hésiter. "
                "« J’ai entendu des cris en traversant le pont. En voyant l’enfant dans l’eau, je n’ai pas réfléchi », raconte Yanis, 22 ans. Il a nagé jusqu’à l’enfant "
                "et l’a ramené au bord en le tenant par le bras. Les pompiers, arrivant quelques minutes plus tard, ont pris en charge le petit garçon, qui va bien. "
                "La mère, pleurant de joie, a remercié le jeune homme. Yanis, lui, reste modeste : « En faisant du sport tous les jours, on apprend à garder son calme. »",
        "ru": "Париж. Во вторник днём шестилетний ребёнок упал в Сену, играя на набережной. Проходивший мимо студент не раздумывая прыгнул в воду. "
              "«Я услышал крики, когда шёл по мосту. Увидев ребёнка в воде, я не думал», — рассказывает 22-летний Янис. Он доплыл до ребёнка и вытащил его на берег, "
              "держа за руку. Пожарные, прибывшие через несколько минут, позаботились о мальчике — с ним всё в порядке. Мать, плача от радости, поблагодарила юношу. "
              "А Янис скромничает: «Когда каждый день занимаешься спортом, учишься сохранять спокойствие».",
        "quiz": [
            Q("Comment l’enfant est-il tombé dans la Seine ?", ["en jouant sur le quai", "en nageant", "en traversant le pont", "en courant après un chien"]),
            Q("Où était Yanis quand il a entendu les cris ?", ["sur le pont", "dans l’eau", "sur le quai", "dans un café"]),
            Q("Comment va l’enfant ?", ["il va bien", "il est à l’hôpital", "il est blessé au bras", "on ne le sait pas encore"]),
            VF("Yanis a hésité avant de sauter.", 1),
            VF("Yanis fait du sport tous les jours.", 0),
            VF("Yanis étudie la médecine.", 2),
        ],
        "hunt": {"q": "Охота на формы: нажми на каждую форму глагола на -ant (не enfant!). Их 7.",
                 "forms": ["jouant", "traversant", "voyant", "tenant", "arrivant", "pleurant", "faisant"]},
        "chunks": [["passer par là", "проходить мимо"], ["sans hésiter", "не раздумывая"], ["ramener au bord", "вытащить на берег"],
                   ["prendre en charge", "позаботиться, взять на себя"], ["pleurer de joie", "плакать от радости"], ["rester modeste", "скромничать"],
                   ["garder son calme", "сохранять спокойствие"]],
    },
    "observe": {
        "intro": "Формы на -ant в заметке:",
        "table": [["Il est tombé en jouant sur le quai.", "en + -ant: когда, во время (одновременно)"], ["Il l’a ramené en le tenant par le bras.", "en + -ant: как, каким способом"],
                  ["En faisant du sport, on apprend…", "en + -ant: если, благодаря тому что"], ["Les pompiers, arrivant quelques minutes plus tard, …", "без en: participe présent = qui sont arrivés (письменный стиль)"]],
        "qs": [dict(C("« Il est tombé en jouant » — кто играл?", ["тот же, кто упал", "кто-то другой"]), fixed=True),
               G("Elle chante en ___ la vaisselle.", "faire · gérondif", "faisant")],
        "rule": "Как образовать gérondif и что он выражает? Ответь одной строкой.",
        "model": "En + основа формы nous + -ant: nous faisons → en faisant. Делает тот же человек, что и в главной части. Значит «когда, пока», «как, каким способом» "
                 "или «если». Исключения: être → étant, avoir → ayant, savoir → sachant.",
    },
    "theory": [
        th("Форма", "Основа nous в настоящем + -ant.",
           table=[["nous parlons", "en parlant"], ["nous finissons", "en finissant"], ["nous prenons", "en prenant"], ["nous faisons", "en faisant"], ["nous lisons", "en lisant"]]),
        th("Три значения", "Одновременность, способ, условие.",
           exs=[["Je chante en cuisinant.", "Я пою, когда готовлю."], ["Il a appris le français en regardant des séries.", "Он выучил французский, смотря сериалы."],
                ["En partant maintenant, tu seras à l’heure.", "Если выйдешь сейчас, успеешь."]]),
        th("Participe présent", "Без en, в письменной речи — вместо qui + глагол: une femme portant un manteau rouge = qui portait. Étant, ayant: étant malade, il n’est pas venu."),
        th("Три исключения", "être → étant, avoir → ayant, savoir → sachant. Остальные — по правилу, даже aller (allant) и venir (venant)."),
    ],
    "topics": [topic("t-gerondif", "Gérondif",
                     ("Il lit le journal en … son café.", ["buvant", "boivant", "boire"]),
                     ("Elle s’est blessée en … .", ["courant", "courrant", "courir"]),
                     ("… malade, il est resté chez lui.", ["Étant", "En être", "Été"]))],
    "exercises": [
        C("faire → en ___", ["faisant", "fairant", "fait"]),
        G("J’ai rencontré Paul en ___ les courses.", "faire · gérondif", "faisant"),
        G("Elle chante en ___ la vaisselle.", "laver · gérondif", "lavant"),
        G("En ___ plus tôt, tu arriveras à l’heure.", "partir · gérondif", "partant"),
        G("Il s’est cassé la jambe en ___ du ski.", "faire · gérondif", "faisant"),
        G("___ malade, elle n’est pas venue.", "être · participe présent", "Étant"),
        G("On apprend une langue en la ___ tous les jours.", "parler · gérondif", "parlant"),
        Q("Ne regarde pas ton téléphone en ___ !", ["conduisant", "conduire", "conduis", "conduit"]),
        M("Соедини", [["en mangeant", "во время еды"], ["en courant", "бегом"], ["en travaillant plus", "если работать больше"], ["ayant fini", "закончив"]]),
        T("Я слушаю музыку, когда готовлю.", "J’écoute de la musique en cuisinant.", "J’écoute de la musique en faisant la cuisine."),
        T("Она упала, выходя из автобуса.", "Elle est tombée en descendant du bus.", "Elle est tombée en sortant du bus."),
        O("Собери: «Он выучил французский, смотря сериалы»", ["Il", "a appris le français", "en regardant", "des séries"], "Il a appris le français en regardant des séries."),
        Q("TCF · ___ les transports en commun, vous protégez l’environnement.", ["En prenant", "En prendre", "En pris", "En prenons"]),
        P(2, "Как всё случилось: факт с gérondif — en traversant…, en sortant…", "Le camion a perdu le contrôle en traversant le pont",
          r"\ben " + W + r"ant\b", "en + -ant", words=(6, 16)),
        P(3, "Что видел свидетель: « En sortant de chez moi, j’ai vu… »", "En sortant de chez moi, j’ai vu de la fumée",
          r"^(« |\" |«|\"|)en " + W + r"ant\b", "начни с « En + -ant »", words=(6, 16)),
    ],
    "sprint": [
        Q("Il lit le journal en ___ son café.", ["buvant", "boivant", "boire", "bu"]),
        Q("En ___ ce livre, tu comprendras.", ["lisant", "lirant", "lire", "lu"]),
        Q("___ fatiguée, je suis restée chez moi.", ["Étant", "En étant été", "Étante", "Été"]),
        Q("Elle s’est blessée en ___ .", ["courant", "courrant", "courir", "couru"]),
        Q("___ la réponse, il a levé la main.", ["Sachant", "Savant", "En savoir", "Su"]),
        Q("Le voleur ___ par la police.", ["a été arrêté", "a arrêté", "est arrêtée", "avait arrêté"]),
        Q("Ce film est apprécié ___ tous.", ["de", "par", "à", "pour"]),
        Q("Il faut que nous ___ ce soir.", ["partions", "partons", "partirons", "partirions"]),
        Q("Je suis contente que tu ___ là.", ["sois", "es", "seras", "étais"]),
        Q("J’ai oublié ___ acheter du pain.", ["d’", "à", "pour", "en"]),
    ],
    "wtext": {
        "intro": "Сегодня в каркас добавились факты и свидетель с gérondif.",
        "micro": [P(4, "Микрозадание: чем всё кончилось — фраза в пассиве: personne n’a été blessé / la rue a été fermée…", "Heureusement, personne n’a été blessé",
                    r"\bété " + W, "a été + причастие", words=(4, 14))],
    },
    "wrap": {"task": "Доделай недоделанное или перескажи вслух историю Яниса, используя 3 формы на -ant.",
             "can": ["образовать gérondif от формы nous: en faisant", "сказать «когда», «как» и «если» через en + -ant", "узнать participe présent в газетном тексте"]},
})

# ================================================================ 23.12 · урок 7.3 · заголовки и passé simple
DAYS.append({
    "date": "2026-12-23", "type": "учебный", "unit": 7, "lesson": "7.3", "minutes": 210,
    "topic": "Заголовки без глагола и passé simple",
    "steps": lesson_steps(
        listening={"items": listen("S81ZKmWnQ4o", "What Are People Doing for Christmas in France? | Easy French 248", "Easy French", "8:34",
                                   "1. Посмотри с французскими субтитрами: что 4 человека делают на Рождество? Запиши по 2–4 слова. "
                                   "2. Выпиши 2 фразы с on, с en + -ant или в пассиве. "
                                   "3. По желанию: скажи вслух, что ты будешь делать на праздники.")},
        course=tv5b1("histoire", "Потом придумай к видео заголовок без глагола: существительное вместо глагола.")),
    "warmup": [
        G("Il lit en ___ le petit-déjeuner.", "prendre · gérondif", "prenant"),
        G("___ malade, il est resté chez lui.", "être · participe présent", "Étant"),
        G("Le pont a été ___ en 1900.", "construire · причастие", "construit"),
        G("Cette actrice est connue ___ tout le monde.", "connaître → de", "de"),
        G("Il faut qu’on ___ .", "partir · subjonctif", "parte"),
    ],
    "doc": {
        "title": "Le vol de la Joconde",
        "who": "Настоящая история 1911 года, пересказанная для урока в стиле старой газеты и учебника истории — в passé simple.",
        "pre": C("« Le vol de la Joconde » — о чём текст?", ["о краже картины из Лувра", "о новой выставке", "о жизни Леонардо", "о ремонте музея"]),
        "listen": "Шаг 1. Послушай без текста и ответь на вопросы. Шаг 2. Открой текст и найди все глаголы в passé simple.",
        "text": "Le 21 août 1911, la Joconde disparut du Louvre. Le musée était fermé ce jour-là, et le vol ne fut découvert que le lendemain. Toute la France fut choquée. "
                "La police interrogea des centaines de personnes ; le poète Apollinaire fut même arrêté, et son ami Picasso dut répondre aux questions des policiers. "
                "Mais on ne trouva rien. Deux ans plus tard, en décembre 1913, un Italien, Vincenzo Peruggia, proposa le tableau à un marchand d’art de Florence. "
                "Cet homme avait travaillé au Louvre : il était sorti du musée avec la Joconde cachée sous sa blouse. Il fut arrêté peu après. "
                "Le tableau revint à Paris en janvier 1914.",
        "ru": "21 августа 1911 года Джоконда исчезла из Лувра. В тот день музей был закрыт, и кражу обнаружили только на следующий день. Вся Франция была потрясена. "
              "Полиция допросила сотни людей; даже поэта Аполлинера арестовали, а его другу Пикассо пришлось отвечать на вопросы полицейских. Но ничего не нашли. "
              "Два года спустя, в декабре 1913-го, итальянец Винченцо Перуджа предложил картину флорентийскому торговцу искусством. Этот человек раньше работал в Лувре: "
              "он вышел из музея с Джокондой, спрятанной под рабочей блузой. Вскоре его арестовали. Картина вернулась в Париж в январе 1914 года.",
        "quiz": [
            Q("Pourquoi le vol ne fut-il découvert que le lendemain ?", ["le musée était fermé ce jour-là", "personne n’aimait ce tableau", "le gardien dormait", "il y avait une grève"]),
            Q("Qui fut arrêté en 1911 ?", ["Apollinaire", "Picasso", "Peruggia", "le directeur du Louvre"]),
            Q("À qui Peruggia proposa-t-il le tableau ?", ["à un marchand d’art de Florence", "au Louvre", "à Picasso", "à un musée de Rome"]),
            VF("Peruggia avait travaillé au Louvre.", 0),
            VF("Le tableau revint à Paris en 1913.", 1),
            VF("Peruggia avait des complices.", 2),
        ],
        "hunt": {"q": "Охота на формы: нажми на каждый глагол в passé simple (disparut, fut…). Их 10.",
                 "forms": ["disparut", "fut", "interrogea", "dut", "trouva", "proposa", "revint"]},
        "chunks": [["disparaître", "исчезнуть"], ["le lendemain", "на следующий день"], ["être choqué", "быть потрясённым"], ["des centaines de", "сотни"],
                   ["un marchand d’art", "торговец искусством"], ["caché sous sa blouse", "спрятанный под блузой"], ["peu après", "вскоре"]],
    },
    "observe": {
        "intro": "Как об этом написали бы газеты — заголовками без глагола:",
        "table": [["la Joconde disparut → Disparition de la Joconde", "disparaître → la disparition"], ["Apollinaire fut arrêté → Arrestation d’Apollinaire", "arrêter → l’arrestation"],
                  ["on découvrit le tableau → Découverte du tableau à Florence", "découvrir → la découverte"], ["le tableau revint → Retour de la Joconde à Paris", "revenir → le retour"]],
        "qs": [dict(C("« Il fut arrêté » = …", ["il a été arrêté", "il sera arrêté", "il était arrêté"]), fixed=True),
               G("fermer → la ___ du musée", "существительное", "fermeture")],
        "rule": "Что такое passé simple и что нужно о нём знать? Ответь одной строкой.",
        "model": "Passé simple — книжный вариант passé composé: в романах, сказках и учебниках истории. Говорить им не нужно, нужно узнавать, обычно в 3-м лице: "
                 "-a / -èrent (il parla, ils parlèrent), -it / -irent (il finit, il prit), -ut / -urent (il fut, il eut, il dut). "
                 "Заголовок газеты чаще всего без глагола: существительное вместо него (arrêter → arrestation).",
    },
    "theory": [
        th("Passé simple: узнавать", "Только 3-е лицо — его встретишь в книгах.",
           table=[["il parla, ils parlèrent", "parler"], ["il finit, il prit, il fit", "finir, prendre, faire"], ["il fut, il eut", "être, avoir"],
                  ["il dut, il put, il voulut", "devoir, pouvoir, vouloir"], ["il vint, il disparut", "venir, disparaître"]]),
        th("Существительное от глагола", "Главные суффиксы.",
           table=[["-tion", "arrêter → arrestation, augmenter → augmentation"], ["-ment", "changer → changement, licencier → licenciement"],
                  ["-ure", "ouvrir → ouverture, fermer → fermeture"], ["-age", "nettoyer → nettoyage, sauver → sauvetage"],
                  ["без суффикса", "voler → vol, retourner → retour, partir → départ"]]),
        th("Заголовки", "Существительное + de: Fermeture de l’usine Renault. Hausse des prix. Arrivée de la neige en Bretagne."),
        th("В TCF", "В чтении TCF заголовки почти всегда без глагола: узнавай, какой глагол за ними стоит."),
    ],
    "topics": [topic("t-nominal", "Существительное от глагола",
                     ("ouvrir → l’…", ["ouverture", "ouvrement", "ouvrage"]),
                     ("arrêter → l’…", ["arrestation", "arrêtement", "arrêtage"]),
                     ("changer → le …", ["changement", "changeage", "changure"]))],
    "exercises": [
        C("ouvrir → l’___", ["ouverture", "ouvrement", "ouvrage"]),
        G("arrêter → l’___", "существительное", "arrestation"),
        G("augmenter → l’___ des prix", "существительное", "augmentation"),
        G("fermer → la ___ de l’usine", "существительное", "fermeture"),
        G("changer → le ___ d’horaire", "существительное", "changement"),
        G("partir → le ___ du président", "существительное", "départ"),
        M("Соедини", [["il fut", "il a été"], ["il eut", "il a eu"], ["il fit", "il a fait"], ["il vint", "il est venu"]]),
        M("Соедини", [["ils parlèrent", "ils ont parlé"], ["elle prit", "elle a pris"], ["on dut", "on a dû"], ["il put", "il a pu"]]),
        C("« La police interrogea des centaines de personnes. » — interrogea =", ["a interrogé", "interrogeait", "interrogera"]),
        T("Заголовок: «Открытие нового моста в Лионе»", "Ouverture d’un nouveau pont à Lyon", "Inauguration d’un nouveau pont à Lyon"),
        T("Заголовок: «Рост цен на бензин»", "Hausse des prix de l’essence", "Augmentation des prix de l’essence", "Augmentation du prix de l’essence", "Hausse du prix de l’essence"),
        O("Собери заголовок: «Арест вора в Париже»", ["Arrestation", "du voleur", "à Paris"], "Arrestation du voleur à Paris"),
        Q("TCF · « Les trains reprendront demain. » → Titre : « ___ du trafic demain »", ["Reprise", "Reprendre", "Repris", "Reprenant"]),
        P(1, "Заголовок твоей заметки без глагола: существительное вместо глагола.", "Incendie dans une boulangerie du centre-ville",
          r"^(" + W + r"(tion|ment|ure|age)|vol|incendie|retour|départ|arrivée|chute|découverte|accident|hausse|baisse)\b",
          "начни с существительного: Vol…, Incendie…, Fermeture…, Découverte…", words=(3, 10)),
        P(4, "Последствия: фраза с существительным вместо глагола — la fermeture de…, l’arrivée des…", "L’arrivée des pompiers a permis de sauver la maison",
          r"\b" + W + r"(tion|ure|age)\b|\b(arrivée|départ|retour|chute|découverte|fermeture|ouverture)\b", "существительное на -tion, -ure, -age или arrivée / départ", words=(6, 16)),
    ],
    "sprint": [
        Q("« Ils arrivèrent à midi. » = Ils ___ à midi.", ["sont arrivés", "arrivaient", "arriveront", "arrivent"]),
        Q("« Elle fut surprise. » = Elle ___ surprise.", ["a été", "sera", "serait", "soit"]),
        Q("« Il eut peur. » = Il ___ peur.", ["a eu", "aura", "aurait", "ait"]),
        Q("construire → la ___", ["construction", "construisure", "constructage", "construite"]),
        Q("licencier → le ___", ["licenciement", "licenciation", "licenciage", "licenciure"]),
        Q("« Le musée ouvrira en mai. » → « ___ du musée en mai »", ["Ouverture", "Ouvrage", "Ouvrement", "Ouvert"]),
        Q("Il s’est blessé en ___ le pain.", ["coupant", "coupé", "couper", "coupait"]),
        Q("Le tableau ___ en 1911.", ["a été volé", "a volé", "est volée", "avait volé"]),
        Q("Il faut que vous ___ la vérité.", ["disiez", "dites", "direz", "diriez"]),
        Q("Je doute qu’il ___ venir.", ["puisse", "peut", "pourra", "pouvait"]),
    ],
    "wtext": {
        "intro": "Сегодня соединяем куски и отвечаем на вопросы журналиста.",
        "show": [["2026-12-21", "e14"], ["2026-12-22", "e14"]],
        "micro": [P(5, "Микрозадание: что будет дальше — пассив в futur: la rue sera fermée…, une enquête sera ouverte…", "Une enquête sera ouverte la semaine prochaine",
                    r"\b(sera|seront) " + W, "sera + причастие", words=(5, 16))],
        "dialog": {"title": "Диалог с Claude: интервью свидетеля",
                   "note": "По желанию — голосом. Скопируй запрос, вставь в Claude и отвечай по одной-две фразы.",
                   "prompt": "Давай разыграем интервью на французском (уровень B1+). Ты — журналист местной газеты Antoine. Я — свидетельница необычного события в моём районе "
                             "(я сама его придумаю). Ты расспрашиваешь меня: что случилось, где и когда, что я делала в этот момент, что видела, кто пострадал, чем всё кончилось, "
                             "что будет дальше. Правила: по одному вопросу за раз. После каждой моей реплики сначала одной строкой по-русски исправь мои ошибки "
                             "(если их нет — напиши «без ошибок»); особенно следи за пассивом (a été + причастие, согласование), gérondif (en + -ant) и временами прошедшего. "
                             "Через 8 вопросов поблагодари меня, предложи заголовок без глагола для заметки и дай по-русски 3 совета. "
                             "Начни: « Bonjour madame, vous avez vu ce qui s’est passé ? Racontez-moi ! »"},
    },
    "wrap": {"task": "Доделай недоделанное или перечитай историю Джоконды, заменяя вслух passé simple на passé composé.",
             "can": ["узнать passé simple: il fut, il eut, il prit, il vint", "образовать существительное от глагола: arrestation, fermeture, départ", "понять заголовок газеты без глагола"]},
})

# ================================================================ 24.12 · урок 7.4 · образец заметки
DAYS.append({
    "date": "2026-12-24", "type": "учебный", "unit": 7, "lesson": "7.4", "minutes": 210,
    "topic": "Заметка о происшествии: цитаты и selon",
    "steps": lesson_steps(
        listening={"items": listen("_CTM1pM6UtY", "E89 La liberté de la presse française est-elle menacée ?", "innerFrench", "38:26",
                                   "1. Слушай первые 15 минут с французскими субтитрами: что запрещает закон, о котором идёт речь? Ответь себе одной фразой. "
                                   "2. Выпиши 2 фразы с пассивом или с selon / d’après. "
                                   "3. По желанию: скажи вслух, откуда ты узнаёшь новости и доверяешь ли им.")},
        course=tv5b1("langue", "Потом выпиши из видео одну фразу в пассиве.")),
    "warmup": [
        G("« Il partit. » → Il ___ parti.", "passé simple → passé composé", "est"),
        G("disparaître → la ___", "существительное", "disparition"),
        G("En ___ la rue, j’ai vu l’accident.", "traverser · gérondif", "traversant"),
        G("Le voleur a été ___ hier.", "arrêter · причастие", "arrêté"),
        G("Le témoin a dit qu’il ___ un cri.", "entendre · plus-que-parfait", "avait entendu"),
    ],
    "doc": {
        "title": "Un sanglier dans une boulangerie de Nancy",
        "who": "Заметка из местной газеты — образец текста недели: те же 5 частей, что в твоём каркасе. Написана для урока.",
        "pre": C("Заголовок: « Un sanglier dans une boulangerie de Nancy ». Что это за текст?", ["заметка о происшествии", "рецепт", "реклама булочной", "рассказ охотника"]),
        "listen": "Шаг 1. Послушай без текста и ответь на вопросы. Шаг 2. Открой текст и найди 5 частей: главное, факты, свидетель, последствия, что дальше.",
        "text": "Jeudi matin, vers 7 heures, un jeune sanglier est entré dans une boulangerie du centre-ville de Nancy. L’animal, venant probablement de la forêt voisine, "
                "a traversé deux rues avant de pousser la porte du magasin. « J’étais en train de servir une cliente quand je l’ai vu sous la table ! », a raconté "
                "la boulangère, Sophie Martin. Les clients se sont réfugiés dans la cuisine en criant. La police a été appelée et le sanglier a été capturé une heure "
                "plus tard par des agents de l’Office français de la biodiversité. Il n’y a pas eu de blessés, mais une vitrine a été cassée. L’animal sera relâché "
                "dans la forêt. Selon la mairie, c’est le troisième sanglier vu en ville depuis le début de l’année : des clôtures seront installées près de la forêt.",
        "ru": "В четверг утром, около 7 часов, молодой кабан зашёл в булочную в центре Нанси. Животное, вероятно, пришло из соседнего леса: оно пересекло две улицы, "
              "прежде чем толкнуть дверь магазина. «Я как раз обслуживала покупательницу и вдруг увидела его под столом!» — рассказала булочница Софи Мартен. "
              "Покупатели с криками укрылись на кухне. Вызвали полицию, и через час кабана поймали сотрудники Французского управления по биоразнообразию. "
              "Пострадавших нет, но разбита витрина. Животное выпустят в лес. По данным мэрии, это уже третий кабан в городе с начала года: возле леса установят ограждения.",
        "quiz": [
            Q("Où le sanglier est-il entré ?", ["dans une boulangerie", "dans une école", "dans la mairie", "dans une maison"]),
            Q("Qui a capturé le sanglier ?", ["des agents de l’Office français de la biodiversité", "la boulangère", "les clients", "des chasseurs"]),
            Q("Que va faire la mairie ?", ["installer des clôtures près de la forêt", "fermer la boulangerie", "interdire la forêt", "acheter des sangliers"]),
            VF("Une personne a été blessée.", 1),
            VF("Le sanglier venait probablement de la forêt.", 0),
            VF("La boulangerie a fermé pour la journée.", 2),
        ],
        "hunt": {"q": "Охота на формы: нажми на причастие в каждой пассивной конструкции (a été / sera / seront + причастие). Их 5.",
                 "forms": ["appelée", "capturé", "cassée", "relâché", "installées"]},
        "chunks": [["un sanglier", "кабан"], ["la forêt voisine", "соседний лес"], ["être en train de", "как раз делать"], ["se réfugier", "укрыться"],
                   ["il n’y a pas eu de blessés", "пострадавших нет"], ["une vitrine", "витрина"], ["selon la mairie", "по данным мэрии"], ["une clôture", "ограждение"]],
    },
    "observe": {
        "intro": "5 частей заметки:",
        "table": [["Jeudi matin, vers 7 heures, un jeune sanglier est entré…", "1. главное: quand, où, qui, quoi"], ["a traversé deux rues avant de pousser la porte", "2. факты по порядку"],
                  ["« J’étais en train de servir… », a raconté la boulangère", "3. свидетель: цитата + a raconté"], ["le sanglier a été capturé…, une vitrine a été cassée", "4. последствия — в пассиве"],
                  ["des clôtures seront installées", "5. что дальше — futur, часто пассив"]],
        "qs": [C("Чем заметка отличается от письма другу?", ["в ней нет «я» автора: факты и цитаты свидетелей", "в ней обращение к читателю на ты", "в ней много вопросов"]),
               G("Le sanglier a été capturé ___ des agents.", "кем", "par")],
        "rule": "Из каких частей состоит заметка о происшествии? Ответь одной строкой.",
        "model": "Заголовок без глагола; первая фраза отвечает на quand, où, qui, quoi; факты по порядку в passé composé; цитата свидетеля (« … », a raconté…); "
                 "последствия — часто в пассиве; в конце — что будет дальше (futur, часто в пассиве) или selon / d’après + источник.",
    },
    "theory": [
        th("Цитата в заметке", "Прямая речь, потом глагол с инверсией: « Je l’ai vu sous la table », a raconté la boulangère. Глаголы: a raconté, a expliqué, a déclaré, a précisé, a ajouté."),
        th("Косвенная речь (юнит 4)", "La boulangère a raconté qu’elle servait une cliente quand elle l’avait vu. Imparfait — фон, plus-que-parfait — то, что было раньше."),
        th("Источник", "Selon / d’après + источник — «по данным, по словам»: selon la mairie, d’après les témoins. С conditionnel — если факт не подтверждён: l’incendie aurait été provoqué par une cigarette."),
        th("Être en train de", "«Как раз делать» в момент события: j’étais en train de servir une cliente."),
    ],
    "topics": [topic("t-article", "Заметка: цитаты и источники",
                     ("« Je n’ai rien vu », … le témoin.", ["a déclaré", "a déclaré que", "il a déclaré"]),
                     ("… la police, le voleur est parti vers le nord.", ["Selon", "Pour", "Malgré"]),
                     ("J’étais en train … dormir.", ["de", "à", "—"]))],
    "exercises": [
        Q("« Je n’ai rien vu », ___ le témoin.", ["a déclaré", "a déclaré que", "déclare-t-il que", "il a déclaré"]),
        Q("___ la police, le voleur est parti vers le nord.", ["Selon", "Pour que", "Malgré", "Grâce"]),
        G("J’étais en ___ de dormir quand le téléphone a sonné.", "как раз", "train"),
        G("Le témoin a dit qu’il ___ un bruit.", "entendre · plus-que-parfait", "avait entendu"),
        G("La boulangère a expliqué qu’elle ___ une cliente.", "servir · imparfait", "servait"),
        G("Des clôtures ___ installées l’année prochaine.", "être · futur", "seront"),
        G("Il n’y a pas ___ de blessés.", "avoir · причастие", "eu"),
        L("Personne n’a été blessé.", ["personne n’a été blessé", "personne n’était blessé", "personne ne sera blessé"], 0),
        T("По словам свидетелей, машина ехала очень быстро.", "Selon les témoins, la voiture roulait très vite.", "D’après les témoins, la voiture roulait très vite."),
        T("Никто не пострадал.", "Personne n’a été blessé.", "Il n’y a pas eu de blessés."),
        M("Соедини", [["quand ?", "jeudi matin"], ["où ?", "dans une boulangerie"], ["qui ?", "un jeune sanglier"], ["conséquence ?", "une vitrine a été cassée"]]),
        O("Собери: «Животное выпустят в лес»", ["L’animal", "sera", "relâché", "dans la forêt"], "L’animal sera relâché dans la forêt."),
        Q("TCF · D’après les premiers témoignages, l’incendie ___ par une cigarette.", ["aurait été provoqué", "aurait provoqué", "serait provoquée", "avait provoqué"]),
        P(3, "Цитата свидетеля: « … », a raconté / a expliqué…", "« J’ai entendu une explosion », a raconté un voisin",
          r"\b(a|ont) (raconté|expliqué|déclaré|précisé|ajouté|dit|affirmé)\b", "« … », a raconté…", words=(6, 18)),
        P(4, "Последствия: personne n’a été blessé / la rue a été fermée…", "La rue a été fermée pendant trois heures", r"\bété " + W, "a été + причастие", words=(5, 16)),
    ],
    "sprint": [
        Q("« J’ai eu peur », ___ la voisine.", ["a raconté", "a raconté que", "raconte qu’", "elle a raconté"]),
        Q("Il a dit qu’il ___ le lendemain.", ["reviendrait", "reviendra", "revient", "revienne"]),
        Q("Elle m’a demandé si je ___ venir.", ["voulais", "veuille", "voudrai", "voulu"]),
        Q("___ la météo, il neigera demain.", ["Selon", "Pour", "Malgré", "Afin de"]),
        Q("L’autoroute ___ fermée pendant deux heures.", ["a été", "a", "sera été", "avait"]),
        Q("Les pompiers sont arrivés en ___ .", ["courant", "courir", "couru", "courent"]),
        Q("« Fermer l’école » → « La ___ de l’école »", ["fermeture", "fermage", "fermement", "fermation"]),
        Q("« Il vint. » = Il ___ .", ["est venu", "viendra", "venait", "vient"]),
        Q("Je voudrais que tu ___ avec moi.", ["viennes", "viens", "viendras", "venais"]),
        Q("Bien qu’il ___ tard, il travaille.", ["soit", "est", "sera", "serait"]),
    ],
    "wtext": {
        "intro": "Разбор образца: так написаны части 1, 3 и 4. Замени подчёркнутые детали своими.",
        "model": "Jeudi matin, [un jeune sanglier] est entré dans [une boulangerie de Nancy]. « [J’étais en train de servir une cliente] », a raconté [la boulangère]. "
                 "[Une vitrine] a été cassée.",
        "micro": [
            P(1, "Деталь 1: первая фраза заметки — quand, où, qui, quoi.", "Samedi soir, un cheval s’est promené dans la rue principale de mon village",
              r"^(lundi|mardi|mercredi|jeudi|vendredi|samedi|dimanche|hier|ce matin|cette nuit|le \d+|la semaine|vers)\b", "начни с даты: Jeudi matin… / Hier… / Le 3 mars…",
              words=(8, 22)),
            P(5, "Деталь 2: последняя фраза — что будет дальше: selon… / … sera + причастие.", "Selon la mairie, des caméras seront installées dans la rue",
              r"\b(selon|d'après)\b|\b(sera|seront) " + W, "selon… / sera + причастие", words=(6, 18)),
        ],
    },
    "wrap": {"task": "Доделай недоделанное или перечитай заметку о кабане и свой каркас вслух.",
             "can": ["построить заметку из 5 частей", "вставить цитату свидетеля: « … », a raconté…", "сослаться на источник: selon, d’après"]},
})

# ================================================================ 25.12 · урок 7.5 · TCF-день
DAYS.append({
    "date": "2026-12-25", "type": "учебный", "unit": 7, "lesson": "7.5", "minutes": 210,
    "topic": "TCF-день: серия № 12 и итог недели",
    "steps": tcf_day_steps(12, tv5b1("environnement", "Потом придумай к видео заголовок без глагола."),
                           rfi("1. Открой последний выпуск и послушай его дважды: без текста, потом с транскрипцией. "
                               "2. Выпиши 3 фразы в пассиве или с selon / d’après. 3. Придумай к каждой новости заголовок без глагола.")),
    "warmup": [
        G("Personne n’a été ___ .", "blesser · причастие", "blessé"),
        G("___ la police, le voleur est parti.", "по словам", "Selon", "D’après"),
        G("J’étais en train ___ lire.", "être en train + ?", "de"),
        G("Des caméras ___ installées.", "être · futur", "seront"),
        G("En ___ du bus, elle est tombée.", "descendre · gérondif", "descendant"),
    ],
    "exercises": [
        Q("Le musée ___ en 1793.", ["a été ouvert", "a été ouverte", "est ouverte", "ont été ouverts"]),
        Q("Il travaille en ___ de la musique.", ["écoutant", "écoutent", "écouter", "écouté"]),
        G("Le voleur a été arrêté ___ deux policiers.", "кем", "par"),
        G("Cette ville est entourée ___ montagnes.", "entourer + ?", "de"),
        G("arriver → l’___ du train", "существительное", "arrivée"),
        G("En ___ ce texte, j’ai compris.", "lire · gérondif", "lisant"),
        G("« Il fit froid. » → Il ___ fait froid.", "passé simple → passé composé", "a"),
        G("Selon le témoin, la voiture ___ très vite.", "rouler · imparfait", "roulait"),
        G("Il faut que la police ___ une enquête.", "ouvrir · subjonctif", "ouvre"),
        T("Мост откроют в мае (в пассиве).", "Le pont sera ouvert en mai."),
        D("Personne n’a été blessé, mais la rue a été fermée."),
        O("Собери: «Выходя из дома, я увидела дым»", ["En sortant", "de chez moi,", "j’ai vu", "de la fumée"], "En sortant de chez moi, j’ai vu de la fumée."),
    ],
    "sprint": [
        Q("La voiture ___ retrouvée hier.", ["a été", "a", "est été", "avait"]),
        Q("Les enfants sont aimés ___ leurs parents.", ["de", "par", "à", "pour"]),
        Q("En ___ vite, tu vas tomber.", ["courant", "courrant", "courir", "couru"]),
        Q("« Elle prit le train. » = Elle ___ le train.", ["a pris", "prenait", "prendra", "prend"]),
        Q("« Augmenter les salaires » → « L’___ des salaires »", ["augmentation", "augmentement", "augmentage", "augmenture"]),
        Q("Il a dit qu’il ___ déjà mangé.", ["avait", "a", "aurait", "était"]),
        Q("Il faut que tu ___ ce document.", ["lises", "lis", "liras", "lirais"]),
        Q("Je doute qu’ils ___ raison.", ["aient", "ont", "auront", "avaient"]),
        Q("Je t’appelle pour que tu ___ .", ["viennes", "viens", "viendras", "venir"]),
        Q("Si j’avais su, je ___ plus tôt.", ["serais partie", "aurais partie", "étais partie", "partirais"]),
    ],
    "wtext": {
        "intro": "Перед субботой: перепиши один факт по-газетному.",
        "micro": [P(2, "Микрозадание: перепиши один факт своей заметки с gérondif или в пассиве.", "En traversant la place, le cheval a renversé une table du marché",
                    r"\ben " + W + r"ant\b|\bété " + W, "en + -ant или a été + причастие", words=(6, 18))],
    },
    "wrap": {"task": "Доделай недоделанное. Вопросы серии, где ошиблась, — в карточки.",
             "can": ["сделать «структуры языка» и чтение TCF на время", "разобрать свои ошибки и превратить их в карточки"]},
})

# ================================================================ 26.12 · урок 7.6 · финал юнита
FENEON_Q = {
    "gloss": [["un fait divers", "заметка о происшествии"], ["une dépêche", "сообщение агентства, депеша"], ["un incendie", "пожар"], ["les dégâts", "ущерб"],
              ["se mettre en grève", "начать забастовку"], ["un cocher de fiacre", "извозчик"], ["un malfaiteur", "злоумышленник"], ["dévaliser", "ограбить"],
              ["s’effondrer", "обрушиться"], ["une perquisition", "обыск"], ["un cuirassé", "броненосец"], ["succomber à ses blessures", "скончаться от ран"]],
    "quiz": [
        C("Где печатались эти заметки?", ["в газете Le Matin в 1906 году", "в журнале Elle", "в сборнике рассказов 1950 года"]),
        C("Какое время чаще всего в заметках?", ["passé composé", "passé simple", "futur"]),
        C("« Les magasins … ont été détruits par un incendie » — это…", ["пассив", "gérondif", "subjonctif"]),
        C("« En chassant aux environs du Luc, le comte … s’est tué » — en chassant =", ["во время охоты", "чтобы охотиться", "после охоты"]),
        C("« … dont les parents habiteraient avenue du Bois-de-Boulogne » — habiteraient здесь значит…", ["по непроверенным данным живут", "будут жить", "жили бы, если бы"]),
        C("« Une maison s’est effondrée, tuant une femme… » — tuant здесь…", ["participe présent: «убив»", "gérondif: «убивая»", "subjonctif"]),
    ],
}

DAYS.append({
    "date": "2026-12-26", "type": "финал", "unit": 7, "lesson": "7.6", "minutes": 120,
    "topic": "Финал юнита: заметка в газету, Фенеон, Lupin",
    "steps": final_steps("120–150",
                         dict({"title": "Félix Fénéon, « Nouvelles en trois lignes »", "book": "Фенеон, « Nouvelles en trois lignes » (Le Matin, 1906)",
                               "part": "заметки за 27 февраля и 2 марта 1906 года",
                               "url": FENEON, "label": "Открыть текст (Wikisource)",
                               "task": "В 1906 году Фенеон писал для газеты Le Matin крошечные заметки о происшествиях — по три строки. Это готовый учебник юнита: пассив, "
                                       "gérondif, participe présent и журналистский conditionnel. Прочитай заметки за 27 февраля и 2 марта (в начале страницы). "
                                       "Многие из них мрачные — это стиль рубрики того времени. Потом выбери одну заметку и перепиши её как заголовок без глагола."}, **FENEON_Q),
                         7, "Лови пассив и gérondif: a été volé, en entrant… — выпиши 5 фраз в поле ниже."),
    "wtext": {
        "intro": "Сайт собрал твои куски за неделю в черновик. Доведи заметку до 120–150 слов: заголовок, главное, факты, свидетель, последствия и что дальше. "
                 "Потом скопируй запрос для Claude, исправь 3 места, которые он отметит, и прочитай заметку вслух.",
        "checklist": ["заголовок без глагола: существительное (Vol…, Incendie…)", "первая фраза: quand, où, qui, quoi",
                      "факты по порядку в passé composé", "минимум 2 фразы в пассиве: a été + причастие", "минимум 1 gérondif: en + -ant",
                      "цитата свидетеля: « … », a raconté…", "источник: selon / d’après", "что будет дальше: sera + причастие", "от 120 до 150 слов"],
    },
    "wrap": {"task": "Итог юнита. Отметь, что получается. Что не получается — повторится спиралью в январе.",
             "unit": True, "can": ["прочитать свою заметку вслух без запинок"]},
})

DAYS.append(sunday("2026-12-27"))

# ================================================================ 28.12 · урок 7.7 · повторение
DAYS.append({
    "date": "2026-12-28", "type": "учебный", "unit": 7, "lesson": "7.7", "minutes": 120,
    "topic": "Повторение юнитов 4–7 перед симуляцией",
    "intro": "Новой грамматики нет: смешанные упражнения по пересказу, «если бы», subjonctif и пассиву, а потом два лёгких видео о Новом годе. "
             "Если в очереди остались недоделанные уроки декабря, сначала закрой их.",
    "steps": [
        {"kind": "review", "title": "Карточки", "min": 20},
        {"kind": "exercises", "title": "Повторение: юниты 4–7", "min": 40},
        {"kind": "sprint", "title": "TCF-спринт", "min": 20},
        {"kind": "listening", "title": "Видео о Новом годе", "min": 30,
         "items": listen("Fb_HHY09z1c", "What Are French People’s New Year’s Resolutions for 2026? | Easy French 250", "Easy French", "9:47",
                         "1. Посмотри с французскими субтитрами: запиши решения 4 человек на новый год. 2. Выпиши 2 фразы с futur или с je voudrais que. "
                         "3. По желанию: скажи вслух 3 своих решения на 2027 год.")
                  + listen("zppduEG_1mE", "How Do French People Celebrate New Year’s Eve? | Easy French 194", "Easy French", "7:54",
                           "По желанию, если осталось время: как французы встречают Новый год? Запиши 3 традиции.")},
        {"kind": "wrap", "title": "Итог дня", "min": 10},
    ],
    "exercises": [
        Q("Si j’avais su, je ___ venue.", ["serais", "aurais", "étais", "suis"]),
        Q("Il faut que tu ___ la vérité.", ["dises", "dis", "diras", "dirais"]),
        Q("Elle m’a dit qu’elle ___ malade.", ["était", "soit", "sera", "serait été"]),
        G("Je regrette de ne pas ___ appris l’anglais.", "avoir · infinitif passé", "avoir"),
        G("Le tableau a été ___ en 1911.", "voler · причастие", "volé"),
        G("En ___ le journal, j’ai appris la nouvelle.", "lire · gérondif", "lisant"),
        G("Je ne pense pas qu’il ___ raison.", "avoir · subjonctif", "ait"),
        G("Il m’a demandé si je ___ venir.", "pouvoir · imparfait", "pouvais"),
        G("___ la pluie, nous sommes sortis.", "несмотря на", "Malgré"),
        G("Je t’explique pour que tu ___ .", "comprendre · subjonctif", "comprennes"),
        G("Quand je suis arrivée, il ___ déjà parti.", "être · plus-que-parfait", "était"),
        T("Если бы я знала, я бы тебе позвонила.", "Si j’avais su, je t’aurais appelé.", "Si j’avais su, je t’aurais appelée.", "Si j’avais su, je t’aurais téléphoné."),
        T("Я рада, что ты здесь.", "Je suis contente que tu sois là.", "Je suis heureuse que tu sois là.", "Je suis ravie que tu sois là."),
        D("Selon la police, personne n’a été blessé."),
        O("Собери: «Мне надо было выучить французский раньше»", ["J’aurais dû", "apprendre", "le français", "plus tôt"], "J’aurais dû apprendre le français plus tôt."),
    ],
    "sprint": [
        Q("Si tu étais venue, tu ___ Paul.", ["aurais rencontré", "avais rencontré", "rencontrerais", "rencontres"]),
        Q("Je veux que vous ___ à l’heure.", ["soyez", "êtes", "serez", "seriez"]),
        Q("Le voleur ___ par la police.", ["a été arrêté", "a arrêté", "est arrêtée", "avait arrêté"]),
        Q("Il est tombé en ___ du vélo.", ["faisant", "fesant", "faire", "fait"]),
        Q("Il a dit qu’il ___ le lendemain.", ["viendrait", "viendra", "vienne", "vient"]),
        Q("Je doute qu’elle ___ venir.", ["puisse", "peut", "pourra", "pourrait"]),
        Q("Il est riche ; ___, il n’est pas heureux.", ["pourtant", "malgré", "même si", "bien que"]),
        Q("Elle a oublié ___ fermer la porte.", ["de", "à", "pour", "en"]),
        Q("« Il fut arrêté. » = Il ___ arrêté.", ["a été", "sera", "serait", "soit"]),
        Q("Je regrette d’___ parti.", ["être", "avoir", "été", "étais"]),
    ],
    "wrap": {"task": "Открой «Карточки → Слова по урокам»: верни отложенные слова декабря, которые уже не пугают. Завтра отдых, послезавтра — симуляция.",
             "can": ["пересказать чужие слова: il a dit que…", "сказать «если бы»: si j’avais su, j’aurais…", "использовать subjonctif после il faut que, je voudrais que",
                     "рассказать о событии в пассиве и с gérondif"]},
})

DAYS.append(sunday("2026-12-29"))

# ================================================================ 30.12 · урок 7.8 · симуляция TCF #4
DAYS.append({
    "date": "2026-12-30", "type": "контроль", "unit": 7, "lesson": "7.8", "minutes": 120,
    "topic": "Симуляция TCF #4: итог декабря",
    "intro": "Последний урок года: только симуляция и карточки. Сравни результат с 1 октября, 7 и 27 ноября — так видно, как ты выросла за три месяца.",
    "steps": [
        {"kind": "review", "title": "Карточки", "min": 15},
        {"kind": "tcf", "title": "Симуляция TCF #4 и разбор", "min": 105, "url": SIM,
         "label": "Открыть симулятор TCF", "sub": "TV5MONDE · Test en conditions réelles · 90 мин",
         "task": "90 минут в реальных условиях: без словаря и без пауз. Потом 15 минут разбора: запиши результат и сравни с прошлыми симуляциями — "
                 "их записи сайт показывает ниже. Слова и конструкции, на которых ошиблась, добавь в карточки.",
         "compare": True, "catch": "Слова и фразы, на которых ошиблась"},
    ],
})

DAYS.append(sunday("2026-12-31"))

# Перевод фразы после ответа (разминка, упражнения, спринт); ключ — full_sentence() из sentences.py.
TR = {
    "Je voudrais que vous puissiez venir.": "Мне бы хотелось, чтобы вы смогли прийти.",
    "Le voleur a été arrêté par la police.": "Вора задержала полиция.",
    "La voiture a été volée hier soir.": "Машину угнали вчера вечером.",
    "Les résultats seront publiés demain.": "Результаты опубликуют завтра.",
    "Cette maison a été construite en 1900.": "Этот дом был построен в 1900 году.",
    "Les enfants ont été sauvés par les pompiers.": "Детей спасли пожарные.",
    "Le musée est fermé le lundi.": "По понедельникам музей закрыт.",
    "Ce professeur est aimé de ses élèves.": "Этого учителя любят ученики.",
    "La porte a été ouverte.": "Дверь открыли.",
    "Le pont sera ouvert en juin.": "Мост откроют в июне.",
    "Les nouvelles mesures ont été annoncées par le gouvernement la semaine dernière.": "Новые меры правительство объявило на прошлой неделе.",
    "Le pont a été construit en 1950.": "Мост построили в 1950 году.",
    "Les voleurs ont été arrêtés par la police.": "Воров задержала полиция.",
    "Cette chanteuse est connue de tout le monde.": "Эту певицу все знают.",
    "La lettre sera envoyée demain.": "Письмо отправят завтра.",
    "Les fenêtres ont été cassées pendant la nuit.": "Ночью окна разбили.",
    "La décision sera annoncée la semaine prochaine.": "Решение объявят на следующей неделе.",
    "Il faut que tu sois prudente.": "Тебе нужно быть осторожной.",
    "Je ne pense pas qu’elle ait raison.": "Не думаю, что она права.",
    "Je t’aiderai à porter ta valise.": "Я помогу тебе донести чемодан.",
    "La voiture a été volée hier.": "Машину угнали вчера.",
    "Je ne pense pas que ce soit vrai.": "Не думаю, что это правда.",
    "J’ai rencontré Paul en faisant les courses.": "Я встретила Поля, когда ходила за продуктами.",
    "Elle chante en lavant la vaisselle.": "Она поёт, когда моет посуду.",
    "En partant plus tôt, tu arriveras à l’heure.": "Если выйдешь пораньше, придёшь вовремя.",
    "Il s’est cassé la jambe en faisant du ski.": "Он сломал ногу, катаясь на лыжах.",
    "Étant malade, elle n’est pas venue.": "Она заболела и поэтому не пришла.",
    "On apprend une langue en la parlant tous les jours.": "Язык учат, разговаривая на нём каждый день.",
    "Ne regarde pas ton téléphone en conduisant !": "Не смотри в телефон за рулём!",
    "Il a appris le français en regardant des séries.": "Он выучил французский, смотря сериалы.",
    "En prenant les transports en commun, vous protégez l’environnement.": "Пользуясь общественным транспортом, вы бережёте природу.",
    "Il lit le journal en buvant son café.": "Он читает газету за чашкой кофе.",
    "En lisant ce livre, tu comprendras.": "Прочитав эту книгу, ты поймёшь.",
    "Étant fatiguée, je suis restée chez moi.": "Я устала и поэтому осталась дома.",
    "Elle s’est blessée en courant.": "Она поранилась на пробежке.",
    "Sachant la réponse, il a levé la main.": "Зная ответ, он поднял руку.",
    "Ce film est apprécié de tous.": "Этот фильм всем нравится.",
    "J’ai oublié d’acheter du pain.": "Я забыла купить хлеб.",
    "Il lit en prenant le petit-déjeuner.": "Он читает за завтраком.",
    "Étant malade, il est resté chez lui.": "Он заболел и поэтому остался дома.",
    "Le pont a été construit en 1900.": "Мост был построен в 1900 году.",
    "Cette actrice est connue de tout le monde.": "Эту актрису все знают.",
    "Il faut qu’on parte.": "Нам нужно идти.",
    "Arrestation du voleur à Paris": "Арест вора в Париже",
    "Il s’est blessé en coupant le pain.": "Он поранился, когда резал хлеб.",
    "Le tableau a été volé en 1911.": "Картину украли в 1911 году.",
    "Je doute qu’il puisse venir.": "Сомневаюсь, что он сможет прийти.",
    "En traversant la rue, j’ai vu l’accident.": "Переходя улицу, я увидела аварию.",
    "Le voleur a été arrêté hier.": "Вора задержали вчера.",
    "Le témoin a dit qu’il avait entendu un cri.": "Свидетель сказал, что услышал крик.",
    "« Je n’ai rien vu », a déclaré le témoin.": "«Я ничего не видел», — заявил свидетель.",
    "Selon la police, le voleur est parti vers le nord.": "По данным полиции, вор ушёл на север.",
    "J’étais en train de dormir quand le téléphone a sonné.": "Я как раз спала, когда зазвонил телефон.",
    "Le témoin a dit qu’il avait entendu un bruit.": "Свидетель сказал, что услышал шум.",
    "La boulangère a expliqué qu’elle servait une cliente.": "Булочница объяснила, что обслуживала покупательницу.",
    "Des clôtures seront installées l’année prochaine.": "Ограждения установят в следующем году.",
    "Il n’y a pas eu de blessés.": "Пострадавших нет.",
    "Personne n’a été blessé.": "Никто не пострадал.",
    "L’animal sera relâché dans la forêt.": "Животное выпустят в лес.",
    "D’après les premiers témoignages, l’incendie aurait été provoqué par une cigarette.": "По первым свидетельствам, пожар, возможно, вызвала сигарета.",
    "« J’ai eu peur », a raconté la voisine.": "«Мне было страшно», — рассказала соседка.",
    "Il a dit qu’il reviendrait le lendemain.": "Он сказал, что вернётся на следующий день.",
    "Elle m’a demandé si je voulais venir.": "Она спросила меня, хочу ли я прийти.",
    "Selon la météo, il neigera demain.": "По прогнозу погоды, завтра будет снег.",
    "L’autoroute a été fermée pendant deux heures.": "Автомагистраль была перекрыта на два часа.",
    "Les pompiers sont arrivés en courant.": "Пожарные прибежали.",
    "Je voudrais que tu viennes avec moi.": "Мне бы хотелось, чтобы ты пошла со мной.",
    "Bien qu’il soit tard, il travaille.": "Хотя уже поздно, он работает.",
    "Selon la police, le voleur est parti.": "По данным полиции, вор скрылся.",
    "J’étais en train de lire.": "Я как раз читала.",
    "Des caméras seront installées.": "Камеры установят.",
    "En descendant du bus, elle est tombée.": "Выходя из автобуса, она упала.",
    "Le musée a été ouvert en 1793.": "Музей открылся в 1793 году.",
    "Il travaille en écoutant de la musique.": "Он работает под музыку.",
    "Le voleur a été arrêté par deux policiers.": "Вора задержали двое полицейских.",
    "Cette ville est entourée de montagnes.": "Этот город окружён горами.",
    "En lisant ce texte, j’ai compris.": "Прочитав этот текст, я поняла.",
    "Selon le témoin, la voiture roulait très vite.": "По словам свидетеля, машина ехала очень быстро.",
    "Il faut que la police ouvre une enquête.": "Полиции нужно начать расследование.",
    "Personne n’a été blessé, mais la rue a été fermée.": "Никто не пострадал, но улицу перекрыли.",
    "En sortant de chez moi, j’ai vu de la fumée.": "Выходя из дома, я увидела дым.",
    "La voiture a été retrouvée hier.": "Машину нашли вчера.",
    "Les enfants sont aimés de leurs parents.": "Родители любят своих детей.",
    "En courant vite, tu vas tomber.": "Если будешь так быстро бегать, упадёшь.",
    "Il a dit qu’il avait déjà mangé.": "Он сказал, что уже поел.",
    "Il faut que tu lises ce document.": "Тебе нужно прочитать этот документ.",
    "Je doute qu’ils aient raison.": "Сомневаюсь, что они правы.",
    "Je t’appelle pour que tu viennes.": "Я звоню, чтобы ты пришла.",
    "Il faut que tu dises la vérité.": "Тебе нужно сказать правду.",
    "Elle m’a dit qu’elle était malade.": "Она сказала мне, что болеет.",
    "Je regrette de ne pas avoir appris l’anglais.": "Жалею, что не выучила английский.",
    "En lisant le journal, j’ai appris la nouvelle.": "Читая газету, я узнала новость.",
    "Il m’a demandé si je pouvais venir.": "Он спросил меня, могу ли я прийти.",
    "Selon la police, personne n’a été blessé.": "По данным полиции, никто не пострадал.",
    "J’aurais dû apprendre le français plus tôt.": "Надо было выучить французский раньше.",
    "Si tu étais venue, tu aurais rencontré Paul.": "Если бы ты пришла, ты бы познакомилась с Полем.",
    "Il est tombé en faisant du vélo.": "Он упал с велосипеда.",
    "Il a dit qu’il viendrait le lendemain.": "Он сказал, что придёт на следующий день.",
    "Je doute qu’elle puisse venir.": "Сомневаюсь, что она сможет прийти.",
    "Elle a oublié de fermer la porte.": "Она забыла закрыть дверь.",
    "Je regrette d’être parti.": "Жалею, что ушёл.",
}
