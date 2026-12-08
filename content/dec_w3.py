# -*- coding: utf-8 -*-
"""Декабрь, неделя 3: юнит 6 « Il faut que… » (14–19.12).

Тексты (правила коливинга, письмо Деду Морозу, реакции читателей, письмо Тома) написаны для уроков.
Видео и ссылки проверены 08.12.2026. Идентификаторы — ключи прогресса: только дописывать в конец.
"""
from units_common import (W, COND, VF, P, Q, lesson_steps, listen, rfi, tv5b1, tcf_day_steps, final_steps, sunday,  # noqa: F401
                          CHEVRE, C, L, G, J, O, D, T, M, th, topic)

UNIT = {
    "id": 6, "name": "Il faut que…",
    "situation": "Советы и правила: помочь другу устроиться на новом месте — что нужно сделать, чего лучше избегать.",
    "can": [
        "сказать, что нужно сделать: il faut que tu fasses…",
        "сказать, чего ты хочешь от других: je voudrais que tu viennes…",
        "выразить радость, страх и сомнение: je suis contente que…, j’ai peur que…, je ne pense pas que…",
        "сказать о цели: pour + инфинитив, pour que + subjonctif, afin de",
        "написать другу письмо-совет на 120–150 слов — письменное задание 2 формата TCF",
    ],
    "task": "Un ami français va venir vivre dans votre ville pendant un an. Écrivez-lui un message pour l’aider : ce qu’il faut qu’il fasse avant et après son arrivée, "
            "ce qu’il doit éviter et ce que vous ferez ensemble. (120–150 mots)",
    "min": 120, "max": 150, "tcf": 2, "level": "B1+",
    "grammar": "subjonctif présent (il faut que, vouloir que, эмоции и сомнение), pour que / afin de, bien que, предлоги после глаголов (oublier de, aider à)",
    "parts": [
        {"n": 1, "fr": "Salut !", "ru": "приветствие и радость, что друг приезжает"},
        {"n": 2, "fr": "Avant de partir", "ru": "что сделать до приезда"},
        {"n": 3, "fr": "Sur place", "ru": "советы на месте"},
        {"n": 4, "fr": "À éviter", "ru": "чего лучше не делать"},
        {"n": 5, "fr": "Ensemble", "ru": "что вы сделаете вместе, прощание"},
    ],
}

DAYS = [sunday("2026-12-13")]

# ================================================================ 14.12 · урок 6.1 · il faut que + subjonctif
DAYS.append({
    "date": "2026-12-14", "type": "учебный", "unit": 6, "lesson": "6.1", "minutes": 210, "unitStart": True,
    "topic": "Subjonctif: il faut que tu fasses",
    "steps": lesson_steps(
        listening={"items": listen("jInw3WBgCAo", "How to Use Devoir in French: Real Life Examples | Super Easy French 193", "Easy French", "8:25",
                                   "1. Посмотри с французскими субтитрами: в каких значениях люди используют devoir? Запиши 3 примера. "
                                   "2. Выпиши 2 фразы с il faut. "
                                   "3. По желанию: скажи вслух 3 вещи, которые тебе нужно сделать на этой неделе: Il faut que je…")},
        course=tv5b1("santé", "Потом выпиши из видео один совет и перепиши его с il faut que.")),
    "warmup": [
        G("Si j’avais su, je ___ restée.", "être · conditionnel passé", "serais"),
        G("___ la fatigue, elle a continué.", "несмотря на", "Malgré"),
        G("Je regrette d’___ dit ça.", "avoir · infinitif passé", "avoir"),
        G("Il travaille ___ je me repose.", "тогда как", "alors que"),
        G("Si j’avais appris le piano, j’en ___ aujourd’hui.", "jouer · смешанное", "jouerais"),
    ],
    "doc": {
        "title": "Bienvenue dans la coloc !",
        "who": "Сообщение Леи новой соседке по квартире. Текст написан для урока: почти все правила — с il faut que.",
        "pre": C("Сообщение называется « Bienvenue dans la coloc ! ». Что в нём будет?", ["правила общей квартиры", "объявление о продаже", "рецепт", "прогноз погоды"]),
        "listen": "Шаг 1. Послушай сообщение без текста и ответь на вопросы TCF. Шаг 2. Открой текст и найди все правила.",
        "text": "Salut Nina ! Bienvenue dans la coloc ! Avant ton arrivée lundi, voici quelques règles. D’abord, il faut que tu prennes tes clés chez la gardienne : "
                "elle part à 18 heures. Ensuite, il faut que chacun fasse le ménage une fois par semaine : on a un planning sur le frigo. Le soir, il faut qu’on soit "
                "calmes après 22 heures, parce que les voisins se plaignent vite. Pour les courses, c’est simple : il faut que tu mettes dix euros par semaine dans "
                "la boîte commune. Et surtout, il ne faut pas que tu oublies de fermer la fenêtre de la salle de bains, sinon le chat sort ! Il faudrait aussi que tu "
                "choisisses une étagère dans la cuisine. Voilà, ce n’est pas compliqué. On est très contents que tu viennes ! Léa",
        "ru": "Привет, Нина! Добро пожаловать в нашу квартиру! Перед твоим приездом в понедельник — несколько правил. Во-первых, тебе нужно забрать ключи у консьержки: "
              "она уходит в 18 часов. Дальше: каждый должен убираться раз в неделю, график висит на холодильнике. Вечером после 22 часов нужно не шуметь, "
              "потому что соседи быстро жалуются. С продуктами просто: кладёшь десять евро в неделю в общую коробку. И главное: не забывай закрывать окно в ванной, "
              "иначе кот убежит! Ещё тебе надо выбрать полку на кухне. Вот и всё, ничего сложного. Мы очень рады, что ты к нам переезжаешь! Леа",
        "quiz": [
            Q("Où Nina doit-elle prendre ses clés ?", ["chez la gardienne", "chez Léa", "à l’agence", "chez les voisins"]),
            Q("Combien met-on dans la boîte commune ?", ["dix euros par semaine", "dix euros par mois", "dix euros par jour", "rien"]),
            Q("Pourquoi faut-il fermer la fenêtre de la salle de bains ?", ["sinon le chat sort", "à cause du froid", "à cause des voisins", "à cause du bruit"]),
            VF("Après 22 heures, il faut être calme.", 0),
            VF("Nina arrive mardi.", 1),
            VF("Léa travaille le soir.", 2),
        ],
        "hunt": {"q": "Охота на формы: нажми на глагол в subjonctif после каждого « que » (il faut que tu…, contents que tu…). Их 7.",
                 "forms": ["prennes", "fasse", "soit", "mettes", "oublies", "choisisses", "viennes"]},
        "chunks": [["une coloc(ation)", "общая квартира"], ["la gardienne", "консьержка"], ["faire le ménage", "убираться"], ["se plaindre", "жаловаться"],
                   ["la boîte commune", "общая касса"], ["sinon", "иначе"], ["une étagère", "полка"]],
    },
    "observe": {
        "intro": "Правила Леи:",
        "table": [["il faut que tu prennes tes clés", "ils prennent → que tu prennes"], ["il faut que tu mettes dix euros", "ils mettent → que tu mettes"],
                  ["il faut que chacun fasse le ménage", "faire → que je fasse (неправильный)"], ["il faut qu’on soit calmes", "être → que je sois (неправильный)"]],
        "qs": [dict(C("После « il faut que » глагол стоит в…", ["subjonctif", "futur", "conditionnel"]), fixed=True),
               G("Il faut que tu ___ ta chambre.", "choisir · subjonctif", "choisisses")],
        "rule": "Как образовать subjonctif présent обычного глагола? Ответь одной строкой.",
        "model": "Берём основу формы ils в настоящем (ils prennent → prenn-) и добавляем -e, -es, -e, -ions, -iez, -ent: que je prenne, que nous prenions. "
                 "Неправильные: être (que je sois), avoir (que j’aie), faire (que je fasse), aller (que j’aille), pouvoir (que je puisse), savoir (que je sache).",
    },
    "theory": [
        th("Что такое subjonctif", "Наклонение для того, что нужно, желательно или вызывает эмоцию — не для фактов. Почти всегда после que."),
        th("Как образовать", "Основа формы ils в настоящем + -e, -es, -e, -ions, -iez, -ent.",
           table=[["parler → ils parlent", "que je parle, que nous parlions"], ["finir → ils finissent", "que je finisse, que nous finissions"],
                  ["prendre → ils prennent", "que je prenne, que nous prenions"], ["écrire → ils écrivent", "que j’écrive, que nous écrivions"]]),
        th("Il faut que", "Il faut que + subjonctif — «нужно, чтобы». Il ne faut pas que — «нельзя, не надо». Il faut + инфинитив — когда говоришь в общем.",
           exs=[["Il faut que tu partes.", "Тебе нужно уйти."], ["Il ne faut pas que tu oublies.", "Тебе нельзя забыть."], ["Il faut partir.", "Надо уходить (всем, вообще)."]]),
        th("Шесть неправильных", "Их нужно знать наизусть: они есть в каждом тесте.",
           table=[["être", "que je sois, que nous soyons"], ["avoir", "que j’aie, que nous ayons"], ["faire", "que je fasse"], ["aller", "que j’aille, que nous allions"],
                  ["pouvoir", "que je puisse"], ["savoir", "que je sache"]]),
    ],
    "topics": [topic("t-subj-falloir", "Il faut que + subjonctif",
                     ("Il faut que tu … patiente.", ["sois", "es", "seras"]),
                     ("Il faut que je … mes devoirs.", ["fasse", "fais", "ferai"]),
                     ("Il faut qu’il … ses clés.", ["prenne", "prend", "prendra"]))],
    "exercises": [
        C("prendre → il faut que tu ___", ["prennes", "prends", "prendras"]),
        J("finir (subjonctif)", [["que je", "finisse"], ["que tu", "finisses"], ["qu’il", "finisse"], ["que nous", "finissions"], ["que vous", "finissiez"], ["qu’ils", "finissent"]],
          q="finir в subjonctif présent"),
        G("Il faut que tu ___ tes devoirs.", "faire · subjonctif", "fasses"),
        G("Il faut que nous ___ à l’heure.", "être · subjonctif", "soyons"),
        G("Il faut qu’elle ___ ce document.", "lire · subjonctif", "lise"),
        G("Il ne faut pas que vous ___ trop tard.", "partir · subjonctif", "partiez"),
        G("Il faut que j’___ un rendez-vous.", "avoir · subjonctif", "aie"),
        L("Il faut que tu viennes.", ["il faut que tu viens", "il faut que tu viennes", "il faut que tu venais"], 1),
        M("Соедини", [["ils prennent →", "que je prenne"], ["ils finissent →", "que je finisse"], ["ils écrivent →", "que j’écrive"], ["ils boivent →", "que je boive"]]),
        T("Тебе нужно отдохнуть.", "Il faut que tu te reposes.", "Tu dois te reposer."),
        T("Нам нужно поговорить.", "Il faut que nous parlions.", "Il faut qu’on parle.", "Nous devons parler.", "On doit parler."),
        O("Собери: «Не надо, чтобы ты волновалась»", ["Il ne faut pas", "que", "tu", "t’inquiètes"], "Il ne faut pas que tu t’inquiètes."),
        Q("TCF · Pour obtenir le visa, il faut que vous ___ un justificatif de domicile.", ["fournissiez", "fournissez", "fournirez", "fourniriez"]),
        P(2, "Первый совет другу, который переезжает в твой город: il faut que tu…", "Il faut que tu trouves un logement avant d’arriver",
          r"\b(faut|faudrait) (que|qu')", "il faut que + subjonctif", words=(6, 16)),
        P(4, "Чего делать не надо: il ne faut pas que tu…", "Il ne faut pas que tu prennes un appartement trop loin du centre",
          r"\bne (faut|faudrait) pas (que|qu')", "il ne faut pas que + subjonctif", words=(6, 18)),
    ],
    "sprint": [
        Q("Il faut que tu ___ patiente.", ["sois", "es", "seras", "serais"]),
        Q("Il faut que nous ___ ce soir.", ["partions", "partons", "partirons", "partirions"]),
        Q("Il faut qu’ils ___ leurs devoirs.", ["fassent", "font", "feront", "faisaient"]),
        Q("Il faut que j’___ le temps.", ["aie", "ai", "aurai", "avais"]),
        Q("Il faut que vous ___ la vérité.", ["disiez", "dites", "direz", "diriez"]),
        Q("Il faut qu’elle ___ ce livre.", ["lise", "lit", "lira", "lirait"]),
        Q("Si tu m’avais appelée, je ___ venue te chercher.", ["serais", "aurais", "étais", "viendrais"]),
        Q("Je l’aime, ___ il est un peu égoïste.", ["même s’", "malgré", "au lieu d’", "pourtant qu’"]),
        Q("Je regrette de ne pas ___ venue.", ["être", "avoir", "été", "étais"]),
        Q("Elle a dit qu’elle ___ le lendemain.", ["viendrait", "viendra-t-elle", "vienne", "viens"]),
    ],
    "wtext": {
        "intro": "Новый юнит — новый текст: письмо-совет другу, который переезжает в твой город. Снова задание 2 TCF, 120–150 слов.",
        "micro": [P(1, "Микрозадание: начало письма — приветствие и новость, что друг приезжает.", "Salut Paul ! Super nouvelle, tu viens vivre à Lyon",
                    r"^(salut|cher|chère|coucou|bonjour|hello)\b", "начни с Salut / Cher… / Coucou", words=(4, 16))],
    },
    "wrap": {"task": "Доделай недоделанное или перечитай вслух правила Леи.",
             "can": ["образовать subjonctif обычного глагола от формы ils", "сказать, что нужно: il faut que tu fasses…", "вспомнить 6 неправильных: sois, aie, fasse, aille, puisse, sache"]},
})

# ================================================================ 15.12 · урок 6.2 · желание: je voudrais que
DAYS.append({
    "date": "2026-12-15", "type": "учебный", "unit": 6, "lesson": "6.2", "minutes": 210,
    "topic": "Je voudrais que tu viennes: желание",
    "steps": lesson_steps(
        listening={"items": listen("l7YozHvHn3E", "E19 La dictature de la santé", "innerFrench", "27:46",
                                   "1. Слушай первые 15 минут с французскими субтитрами: какие правила о здоровье нам навязывают, по мнению ведущего? Запиши 3. "
                                   "2. Выпиши 2 фразы с il faut или on doit. "
                                   "3. По желанию: скажи вслух, что, по-твоему, нужно делать для здоровья: Il faut qu’on…")},
        course=tv5b1("logement", "Потом сформулируй одно правило для соседей по дому: Il faut que tout le monde…")),
    "warmup": [
        G("Il faut que tu ___ patiente.", "être · subjonctif", "sois"),
        G("Il faut que je ___ mes devoirs.", "faire · subjonctif", "fasse"),
        G("Il ne faut pas qu’il ___ trop tard.", "partir · subjonctif", "parte"),
        G("Il faut qu’on ___ ensemble.", "parler · subjonctif", "parle"),
        G("Si j’avais su, je ___ venue.", "être · conditionnel passé", "serais"),
    ],
    "doc": {
        "title": "Cher Père Noël…",
        "who": "Письмо Деду Морозу от взрослой женщины, Элен. Написано для урока: в нём одни пожелания — и почти все с subjonctif.",
        "pre": C("Взрослая пишет письмо Деду Морозу. Что она попросит?", ["не подарки, а чтобы у близких всё было хорошо", "новую машину", "отпуск на море", "ничего, это шутка"]),
        "listen": "Шаг 1. Послушай письмо без текста и ответь на вопросы. Шаг 2. Открой текст и найди все пожелания.",
        "text": "Cher Père Noël, cette année, je ne te demande pas de cadeaux. Je voudrais simplement que mon fils aille mieux à l’école et qu’il fasse ses devoirs "
                "sans pleurer. J’aimerais que mon mari puisse enfin prendre des vacances : il travaille trop. Je souhaite que ma mère soit en bonne santé et qu’elle "
                "vienne passer Noël avec nous. Pour mes voisins, je veux qu’ils sachent que leur musique s’entend jusqu’à minuit ! Et pour moi ? Je voudrais avoir "
                "un peu plus de temps pour lire. Je préfère que tu ne m’apportes rien de plus : j’ai déjà tout. Merci d’avance, Père Noël. Ah, et j’aimerais que mes "
                "enfants aient un peu de patience le matin du 25 ! Hélène",
        "ru": "Дорогой Дед Мороз, в этом году я не прошу у тебя подарков. Я просто хочу, чтобы сын лучше учился и делал уроки без слёз. "
              "Мне бы хотелось, чтобы муж наконец смог взять отпуск: он слишком много работает. Желаю, чтобы мама была здорова и приехала встречать Рождество с нами. "
              "А соседям — пусть знают, что их музыку слышно до полуночи! А мне? Мне бы хотелось чуть больше времени на чтение. Больше ничего мне не приноси: "
              "у меня уже всё есть. Заранее спасибо, Дед Мороз. Ах да, и пусть мои дети утром 25-го проявят немного терпения! Элен",
        "quiz": [
            Q("Que souhaite Hélène pour son mari ?", ["qu’il puisse prendre des vacances", "qu’il trouve un travail", "qu’il fasse du sport", "qu’il lise plus"]),
            Q("Que souhaite-t-elle pour sa mère ?", ["qu’elle soit en bonne santé et vienne à Noël", "qu’elle parte en voyage", "qu’elle change d’appartement", "qu’elle appelle plus souvent"]),
            Q("Qu’est-ce que les voisins doivent savoir ?", ["qu’on entend leur musique jusqu’à minuit", "qu’Hélène déménage", "que le chat est perdu", "qu’il y a une fête le 25"]),
            VF("Hélène demande beaucoup de cadeaux.", 1),
            VF("Hélène voudrait avoir plus de temps pour lire.", 0),
            VF("Le fils d’Hélène a dix ans.", 2),
        ],
        "hunt": {"q": "Охота на формы: нажми на каждый глагол в subjonctif после que. Их 8.",
                 "forms": ["aille", "fasse", "puisse", "soit", "vienne", "sachent", "apportes", "aient"]},
        "chunks": [["je ne te demande pas de cadeaux", "я не прошу у тебя подарков"], ["aller mieux à l’école", "лучше учиться"], ["être en bonne santé", "быть здоровой"],
                   ["passer Noël avec nous", "встретить Рождество с нами"], ["ça s’entend", "это слышно"], ["merci d’avance", "заранее спасибо"],
                   ["avoir de la patience", "проявить терпение"]],
    },
    "observe": {
        "intro": "Пожелания Элен:",
        "table": [["je voudrais que mon fils aille mieux", "хочу, чтобы ДРУГОЙ… → que + subjonctif"], ["je souhaite que ma mère soit en bonne santé", "souhaiter que + subjonctif"],
                  ["je veux qu’ils sachent", "vouloir que + subjonctif"], ["je voudrais avoir plus de temps", "хочу САМА → инфинитив, без que"]],
        "qs": [C("« Je veux partir » или « Je veux que je parte »?", ["Je veux partir", "Je veux que je parte"]),
               G("J’aimerais que tu ___ là.", "être · subjonctif", "sois")],
        "rule": "Когда после vouloir нужен subjonctif, а когда инфинитив? Ответь одной строкой.",
        "model": "Vouloir, aimer, souhaiter, préférer + que + subjonctif, когда желаешь чего-то ДРУГОМУ: je veux que tu viennes. "
                 "Если субъект тот же — инфинитив без que: je veux venir. Espérer — исключение: j’espère que + индикатив (j’espère qu’il viendra).",
    },
    "theory": [
        th("Желание", "Vouloir / aimer / souhaiter / préférer / demander que + subjonctif.",
           exs=[["Je veux que tu viennes.", "Я хочу, чтобы ты пришла."], ["Il préfère que nous restions.", "Он предпочитает, чтобы мы остались."]]),
        th("Тот же субъект", "Если хочешь сама — инфинитив: je veux venir, j’aimerais partir. « Je veux que je vienne » — ошибка."),
        th("Espérer — исключение", "J’espère que + индикатив (часто futur): j’espère que tu viendras."),
        th("Глаголы с двумя основами", "В формах nous и vous основа берётся от nous в настоящем.",
           table=[["venir", "que je vienne — que nous venions"], ["prendre", "que je prenne — que nous prenions"], ["boire", "que je boive — que nous buvions"],
                  ["voir", "que je voie — que nous voyions"], ["vouloir", "que je veuille — que nous voulions"], ["aller", "que j’aille — que nous allions"]]),
    ],
    "topics": [topic("t-subj-vouloir", "Vouloir que + subjonctif",
                     ("Je veux que tu … la vérité.", ["saches", "sais", "sauras"]),
                     ("J’aimerais qu’il … venir.", ["puisse", "peut", "pourra"]),
                     ("Je voudrais … en vacances (сама).", ["partir", "que je parte", "que je pars"]))],
    "exercises": [
        Q("Je veux que tu ___ avec nous.", ["viennes", "viens", "viendras", "venais"]),
        J("aller (subjonctif)", [["que j’", "aille"], ["que tu", "ailles"], ["qu’il", "aille"], ["que nous", "allions"], ["que vous", "alliez"], ["qu’ils", "aillent"]],
          q="aller в subjonctif présent"),
        G("Je voudrais qu’il ___ la vérité.", "savoir · subjonctif", "sache"),
        G("Elle souhaite que ses enfants ___ heureux.", "être · subjonctif", "soient"),
        G("J’aimerais que vous ___ venir.", "pouvoir · subjonctif", "puissiez"),
        G("Mes parents veulent que j’___ à l’université.", "aller · subjonctif", "aille"),
        G("Je préfère que nous ___ demain.", "partir · subjonctif", "partions"),
        Q("Je veux ___ en France.", ["vivre", "que je vive", "que je vis", "vivrais"]),
        L("J’aimerais que tu sois là.", ["j’aimerais que tu sois là", "j’aimerais que tu es là", "j’aimerais être là"], 0),
        T("Я хочу, чтобы ты пришла.", "Je veux que tu viennes."),
        T("Мама хочет, чтобы мы были счастливы.", "Ma mère veut que nous soyons heureux.", "Ma mère veut qu’on soit heureux.", "Ma mère veut que nous soyons heureuses.",
          "Maman veut que nous soyons heureux.", "Maman veut qu’on soit heureux."),
        O("Собери: «Мне бы хотелось, чтобы он мог приехать»", ["J’aimerais", "qu’il", "puisse", "venir"], "J’aimerais qu’il puisse venir."),
        Q("TCF · La direction souhaite que tous les employés ___ à la réunion.", ["participent", "participeront", "participaient", "participeraient"]),
        P(3, "Совет на месте: je voudrais que tu… / je te conseille de…", "Je voudrais que tu goûtes la cuisine lyonnaise",
          r"\b(voudrais|veux|aimerais|souhaite|préfère|conseille) (que|qu'|de|d')", "je voudrais que… / je te conseille de…", words=(6, 16)),
        P(5, "Чего ты хочешь для вашей встречи: j’aimerais qu’on… / je voudrais que nous…", "J’aimerais qu’on aille ensemble au marché de Noël",
          r"\b(voudrais|veux|aimerais|souhaite) (que|qu')", "j’aimerais que + subjonctif", words=(6, 16)),
    ],
    "sprint": [
        Q("Je veux que tu ___ la vérité.", ["saches", "sais", "sauras", "savais"]),
        Q("Il faut que nous ___ à la banque.", ["allions", "allons", "irons", "irions"]),
        Q("Elle voudrait que je ___ plus patiente.", ["sois", "suis", "serai", "serais"]),
        Q("J’aimerais que vous ___ un peu.", ["attendiez", "attendez", "attendrez", "attendriez"]),
        Q("Je préfère ___ seule.", ["partir", "que je parte", "que je pars", "partirais"]),
        Q("Il faut qu’ils ___ de la patience.", ["aient", "ont", "auront", "avaient"]),
        Q("Je souhaite qu’il ___ venir.", ["puisse", "peut", "pourra", "pouvait"]),
        Q("Si nous ___ plus tôt, nous l’aurions vu.", ["étions arrivés", "serions arrivés", "arrivions", "sommes arrivés"]),
        Q("Elle travaille ___ son mari ne fait rien.", ["alors que", "malgré", "au lieu de", "même"]),
        Q("Tu ___ pu m’aider !", ["aurais", "avais", "serais", "auras"]),
    ],
    "wtext": {
        "intro": "Сегодня в каркас добавились части 3 и 5: советы на месте и ваши планы.",
        "micro": [P(2, "Микрозадание: что другу сделать до приезда? Avant de partir, il faut que tu…", "Avant de partir, il faut que tu demandes ton visa",
                    r"\bavant (de|d')\b.*\b(faut|faudrait) (que|qu')", "avant de…, потом il faut que", words=(8, 20))],
    },
    "wrap": {"task": "Доделай недоделанное или напиши вслух своё письмо Деду Морозу из трёх фраз: Je voudrais que…",
             "can": ["сказать, чего хочешь от других: je voudrais que tu viennes", "выбрать между « je veux partir » и « je veux que tu partes »", "образовать subjonctif от venir, prendre, aller, vouloir"]},
})

# ================================================================ 16.12 · урок 6.3 · эмоции и сомнение
DAYS.append({
    "date": "2026-12-16", "type": "учебный", "unit": 6, "lesson": "6.3", "minutes": 210,
    "topic": "Je suis contente que…, je ne pense pas que…",
    "steps": lesson_steps(
        listening={"items": listen("0R7rt5YKbdE", "What Makes The French Angry? (B2 Listening Comprehension)", "Easy French", "10:22",
                                   "1. Посмотри с французскими субтитрами: что раздражает 4 человек? Запиши по-французски 2–4 слова на каждого. "
                                   "2. Выпиши 2 фразы, где говорят об эмоциях: ça m’énerve que…, je n’aime pas que… "
                                   "3. По желанию: скажи вслух, что раздражает тебя: Ça m’énerve que les gens…")},
        course=tv5b1("médias", "Потом напиши одну реакцию на видео: Je suis surprise que… / Je ne pense pas que…")),
    "warmup": [
        G("Je veux que tu ___ la vérité.", "savoir · subjonctif", "saches"),
        G("J’aimerais qu’il ___ venir.", "pouvoir · subjonctif", "puisse"),
        G("Il faut que nous ___ à la gare.", "aller · subjonctif", "allions"),
        G("Je voudrais ___ en vacances.", "тот же субъект → инфинитив", "partir", "aller"),
        G("___ la pluie, nous sommes sortis.", "несмотря на", "Malgré"),
    ],
    "doc": {
        "title": "Un centre-ville sans voitures ?",
        "who": "Реакции читателей местной газеты на запрет машин в центре. Текст написан для урока: эмоции и сомнения — с subjonctif.",
        "pre": C("Город запрещает машины в центре. Что будет в статье?", ["мнения жителей за и против", "расписание автобусов", "реклама машин", "прогноз погоды"]),
        "listen": "Шаг 1. Послушай без текста и ответь на вопросы. Шаг 2. Открой текст и найди, кто «за», а кто «против».",
        "text": "Le centre-ville sans voitures ? Quelques réactions de nos lecteurs. « Je suis ravie que la ville fasse enfin quelque chose contre la pollution. "
                "Mes enfants pourront aller à l’école à vélo », écrit Julie. Paul, lui, est moins enthousiaste : « J’ai peur que les commerçants perdent leurs clients. "
                "Je ne pense pas que les gens viennent faire leurs courses en bus. » Pour Karim, chauffeur de taxi, « c’est dommage qu’on ne nous ait pas demandé "
                "notre avis ». Enfin, Monique, 78 ans, s’inquiète : « Je doute que les bus soient assez nombreux pour les personnes âgées. » Mais elle ajoute : "
                "« Je pense que c’est une bonne idée pour l’avenir. »",
        "ru": "Центр города без машин? Несколько реакций наших читателей. «Я очень рада, что город наконец что-то делает против загрязнения. "
              "Мои дети смогут ездить в школу на велосипеде», — пишет Жюли. Поль настроен не так восторженно: «Боюсь, что магазины потеряют клиентов. "
              "Не думаю, что люди будут ездить за покупками на автобусе». Для Карима, таксиста, «жаль, что у нас не спросили мнения». "
              "Наконец, 78-летняя Моника беспокоится: «Сомневаюсь, что автобусов хватит для пожилых». Но добавляет: «Думаю, что для будущего это хорошая идея».",
        "quiz": [
            Q("Pourquoi Julie est-elle contente ?", ["la ville agit contre la pollution", "elle n’aime pas les vélos", "elle a acheté une voiture", "les bus sont gratuits"]),
            Q("De quoi Paul a-t-il peur ?", ["que les commerçants perdent leurs clients", "que les bus soient en retard", "qu’il pleuve", "que ses enfants aient un accident"]),
            Q("Quel est le métier de Karim ?", ["chauffeur de taxi", "commerçant", "journaliste", "conducteur de bus"]),
            VF("Monique est contre le projet.", 1),
            VF("Karim aurait voulu donner son avis.", 0),
            VF("Julie a trois enfants.", 2),
        ],
        "hunt": {"q": "Охота на формы: нажми на каждый глагол в subjonctif. Их 5.", "forms": ["fasse", "perdent", "viennent", "ait", "soient"]},
        "chunks": [["je suis ravie que", "я очень рада, что"], ["j’ai peur que", "боюсь, что"], ["je ne pense pas que", "не думаю, что"],
                   ["c’est dommage que", "жаль, что"], ["donner son avis", "высказать мнение"], ["je doute que", "сомневаюсь, что"], ["les personnes âgées", "пожилые люди"]],
    },
    "observe": {
        "intro": "Реакции читателей:",
        "table": [["Je suis ravie que la ville fasse…", "эмоция + que → subjonctif"], ["J’ai peur que les commerçants perdent…", "страх → subjonctif"],
                  ["Je ne pense pas que les gens viennent…", "отрицание мнения = сомнение → subjonctif"], ["Je pense que c’est une bonne idée.", "мнение, уверенность → индикатив"]],
        "qs": [dict(C("« Je pense que c’est… » — c’est в каком наклонении?", ["индикатив", "subjonctif"]), fixed=True),
               G("Je ne pense pas que ce ___ une bonne idée.", "être · subjonctif", "soit")],
        "rule": "После каких выражений нужен subjonctif, а после каких — индикатив? Ответь одной строкой.",
        "model": "Subjonctif — после эмоций (je suis contente, j’ai peur, c’est dommage que), сомнения (je doute que) и отрицательного мнения (je ne pense pas que). "
                 "Индикатив — после уверенности и мнения: je pense que, je crois que, je suis sûre que, il est évident que.",
    },
    "theory": [
        th("Эмоции", "Être content / ravi / triste / surpris que, avoir peur que, c’est dommage que + subjonctif.",
           exs=[["Je suis contente que tu sois là.", "Я рада, что ты здесь."], ["C’est dommage qu’il pleuve.", "Жаль, что идёт дождь."]]),
        th("Мнение и сомнение", "Je pense / je crois que + индикатив. Je ne pense pas / je ne crois pas / je doute que + subjonctif.",
           table=[["Je pense qu’il a raison.", "индикатив"], ["Je ne pense pas qu’il ait raison.", "subjonctif"], ["Je doute qu’il ait raison.", "subjonctif"],
                  ["Je suis sûre qu’il a raison.", "индикатив"]]),
        th("Совет", "Il vaut mieux que + subjonctif — «лучше бы»: il vaut mieux que tu prennes le train."),
        th("Bien que", "Теперь ты знаешь subjonctif: bien que + любой глагол в subjonctif — bien qu’il fasse froid, bien qu’elle soit fatiguée."),
    ],
    "topics": [topic("t-subj-emotion", "Эмоции и сомнение + subjonctif",
                     ("Je suis contente que tu … là.", ["sois", "es", "seras"]),
                     ("Je pense qu’il … raison.", ["a", "ait", "aie"]),
                     ("Je ne pense pas qu’il … raison.", ["ait", "a", "aura"]))],
    "exercises": [
        Q("Je suis contente que tu ___ là.", ["sois", "es", "seras", "étais"]),
        Q("Je pense qu’il ___ raison.", ["a", "ait", "aie", "ayez"]),
        G("J’ai peur qu’il ___ trop tard.", "être · subjonctif", "soit"),
        G("Je ne pense pas qu’elle ___ venir.", "pouvoir · subjonctif", "puisse"),
        G("C’est dommage que vous ___ partir.", "devoir · subjonctif", "deviez"),
        G("Je doute qu’ils ___ la réponse.", "savoir · subjonctif", "sachent"),
        G("Je suis sûre qu’il ___ demain.", "venir · futur (уверенность)", "viendra"),
        G("Bien qu’il ___ froid, nous sortons.", "faire · subjonctif", "fasse"),
        M("Соедини", [["Je pense qu’", "il a raison."], ["Je ne pense pas qu’", "il ait raison."], ["Je suis sûre qu’", "il viendra."], ["J’ai peur qu’", "il ne vienne pas."]]),
        T("Я рада, что ты приезжаешь.", "Je suis contente que tu viennes.", "Je suis ravie que tu viennes.", "Je suis heureuse que tu viennes."),
        T("Я не думаю, что это хорошая идея.", "Je ne pense pas que ce soit une bonne idée.", "Je ne crois pas que ce soit une bonne idée."),
        O("Собери: «Жаль, что ты не можешь прийти»", ["C’est dommage", "que", "tu ne puisses pas", "venir"], "C’est dommage que tu ne puisses pas venir."),
        Q("TCF · Bien que le projet ___ coûteux, la mairie l’a accepté.", ["soit", "est", "sera", "serait"]),
        P(1, "Начало письма: радость, что друг приезжает — je suis contente que tu… / je suis ravie que tu…", "Je suis tellement contente que tu viennes vivre ici",
          r"\b(contente?|ravie?|heureuse|heureux) (que|qu')", "je suis contente / ravie que + subjonctif", words=(5, 16)),
        P(4, "Чего ты боишься для друга: j’ai peur que tu… / je ne pense pas que ce soit…", "J’ai peur que tu trouves les loyers très chers",
          r"\b(peur|doute|pense pas|crois pas|dommage) (que|qu')", "j’ai peur que / je ne pense pas que + subjonctif", words=(6, 16)),
    ],
    "sprint": [
        Q("Je suis ravie que vous ___ venus.", ["soyez", "êtes", "serez", "seriez"]),
        Q("Je crois qu’il ___ malade.", ["est", "soit", "sois", "soient"]),
        Q("Je ne crois pas qu’il ___ malade.", ["soit", "est", "sera", "était"]),
        Q("J’ai peur que nous ___ en retard.", ["soyons", "sommes", "serons", "serions"]),
        Q("C’est dommage qu’elle ne ___ pas là.", ["soit", "est", "sera", "était"]),
        Q("Bien qu’elle ___ fatiguée, elle travaille.", ["soit", "est", "sera", "serait"]),
        Q("Je veux que tu ___ ce film.", ["voies", "vois", "verras", "verrais"]),
        Q("Il faut que vous ___ votre passeport.", ["preniez", "prenez", "prendrez", "prendriez"]),
        Q("Si j’avais eu le temps, je ___ venue.", ["serais", "aurais", "étais", "suis"]),
        Q("___ ses efforts, il a raté l’examen.", ["Malgré", "Bien que", "Même si", "Pourtant"]),
    ],
    "wtext": {
        "intro": "Сегодня соединяем куски и отвечаем на вопросы друга, который собирается приехать.",
        "show": [["2026-12-14", "e14"], ["2026-12-15", "e14"]],
        "micro": [P(3, "Микрозадание: совет на месте с причиной — il vaut mieux que tu… parce que…", "Il vaut mieux que tu prennes le vélo parce que les bus sont souvent en retard",
                    r"\bmieux (que|qu')", "il vaut mieux que + subjonctif", words=(8, 20))],
        "dialog": {"title": "Диалог с Claude: друг готовится к переезду",
                   "note": "По желанию — голосом. Скопируй запрос, вставь в Claude и отвечай по одной-две фразы.",
                   "prompt": "Давай разыграем диалог на французском (уровень B1). Ты — мой друг-француз Hugo: через месяц ты переезжаешь на год в мой город "
                             "и очень волнуешься. Ты задаёшь мне вопросы: что нужно сделать до приезда, где жить, как передвигаться, чего опасаться, что мы будем делать вместе. "
                             "Правила: по одному вопросу за раз. После каждой моей реплики сначала одной строкой по-русски исправь мои ошибки (если их нет — напиши «без ошибок»); "
                             "особенно следи за subjonctif после il faut que, je voudrais que, j’ai peur que, je ne pense pas que и за индикативом после je pense que. "
                             "Через 8 вопросов поблагодари меня и дай по-русски 3 совета. Начни: « Salut ! Alors, dis-moi, qu’est-ce qu’il faut que je fasse avant de partir ? »"},
    },
    "wrap": {"task": "Доделай недоделанное или перечитай реакции читателей вслух.",
             "can": ["выразить эмоцию: je suis contente que tu sois là", "выразить сомнение: je ne pense pas que ce soit…", "оставить индикатив после je pense que, je suis sûre que"]},
})

# ================================================================ 17.12 · урок 6.4 · цель, предлоги после глаголов, образец текста
DAYS.append({
    "date": "2026-12-17", "type": "учебный", "unit": 6, "lesson": "6.4", "minutes": 210,
    "topic": "Pour que, afin de; oublier de, aider à",
    "steps": lesson_steps(
        listening={"items": rfi("1. Открой последний выпуск и послушай его дважды: без текста, потом с транскрипцией. "
                                "2. Найди в транскрипции фразы с pour, afin de или pour que и выпиши их. "
                                "3. Выбери одну новость и дай совет её герою: Il faudrait que…")},
        course=tv5b1("histoire", "Потом выпиши из видео одну фразу с pour или afin de.")),
    "warmup": [
        G("Je suis contente que tu ___ là.", "être · subjonctif", "sois"),
        G("Je ne pense pas qu’il ___ venir.", "pouvoir · subjonctif", "puisse"),
        G("Je pense qu’il ___ raison.", "avoir · индикатив", "a"),
        G("Il vaut mieux que tu ___ maintenant.", "partir · subjonctif", "partes"),
        G("C’est dommage que vous ___ partir.", "devoir · subjonctif", "deviez"),
    ],
    "doc": {
        "title": "Message de Thomas à Ana",
        "who": "Письмо Тома подруге, которая переезжает в Лион, — образец текста недели: те же 5 частей, что в твоём каркасе. Написано для урока.",
        "pre": C("Том пишет подруге, которая переезжает в его город. Что будет в письме?", ["советы и планы на первые дни", "приглашение на свадьбу", "жалоба", "реклама квартиры"]),
        "listen": "Шаг 1. Послушай без текста и ответь на вопросы. Шаг 2. Открой текст и найди 5 частей: приветствие, до приезда, на месте, чего избегать, вместе.",
        "text": "Salut Ana ! Je suis tellement content que tu viennes vivre à Lyon ! Avant de partir, il faut que tu fasses ta demande de logement étudiant : "
                "les places partent vite. N’oublie pas de prendre une assurance santé, afin de ne pas payer le médecin trop cher. Quand tu seras là, je te conseille "
                "d’acheter un abonnement de vélo : c’est le moyen le plus rapide pour circuler. Je t’aiderai à ouvrir un compte en banque pour que tu puisses recevoir "
                "ta bourse. Par contre, il ne faut pas que tu habites trop loin du centre, sinon tu passeras ta vie dans le métro ! Et surtout, essaie de parler "
                "français avec tout le monde, même si c’est difficile au début. Le premier week-end, on ira au marché de la Croix-Rousse pour que tu découvres "
                "la cuisine lyonnaise. J’ai hâte que tu sois là ! Bises, Thomas",
        "ru": "Привет, Ана! Я так рад, что ты переезжаешь в Лион! До отъезда тебе нужно подать заявку на студенческое общежитие: места быстро заканчиваются. "
              "Не забудь оформить медицинскую страховку, чтобы не платить врачу слишком много. Когда приедешь, советую купить абонемент на велосипед: "
              "это самый быстрый способ передвигаться. Я помогу тебе открыть счёт в банке, чтобы ты могла получать стипендию. Зато не надо жить слишком далеко от центра, "
              "иначе проведёшь всю жизнь в метро! И главное — старайся говорить по-французски со всеми, даже если сначала трудно. В первые выходные мы пойдём "
              "на рынок Круа-Рус, чтобы ты попробовала лионскую кухню. Жду не дождусь, когда ты приедешь! Целую, Том",
        "quiz": [
            Q("Que doit faire Ana avant de partir ?", ["faire une demande de logement étudiant", "acheter un vélo", "ouvrir un compte en banque", "réserver un hôtel"]),
            Q("Pourquoi Thomas l’aidera-t-il à ouvrir un compte en banque ?", ["pour qu’elle puisse recevoir sa bourse", "pour payer le loyer", "pour acheter un vélo", "pour voyager"]),
            Q("Où iront-ils le premier week-end ?", ["au marché de la Croix-Rousse", "au musée", "à la montagne", "à Paris"]),
            VF("Thomas conseille à Ana d’habiter loin du centre.", 1),
            VF("Thomas conseille d’acheter un abonnement de vélo.", 0),
            VF("Ana va étudier la médecine.", 2),
        ],
        "hunt": {"q": "Охота на формы: нажми на слова, которые вводят цель: pour и afin. Их 4.", "forms": ["pour", "afin"]},
        "chunks": [["faire une demande de logement", "подать заявку на жильё"], ["une assurance santé", "медицинская страховка"], ["un abonnement", "абонемент"],
                   ["ouvrir un compte en banque", "открыть счёт в банке"], ["une bourse", "стипендия"], ["passer sa vie dans le métro", "проводить всю жизнь в метро"],
                   ["j’ai hâte que tu sois là", "жду не дождусь, когда ты приедешь"]],
    },
    "observe": {
        "intro": "Цель и предлоги в письме Тома:",
        "table": [["afin de ne pas payer trop cher", "afin de + инфинитив: та же Ана"], ["pour que tu puisses recevoir ta bourse", "pour que + subjonctif: Том помогает, Ана получает"],
                  ["n’oublie pas de prendre", "oublier DE"], ["je t’aiderai à ouvrir", "aider À"], ["essaie de parler", "essayer DE"]],
        "qs": [C("« Je travaille pour gagner de l’argent » — кто зарабатывает?", ["тот же, кто работает", "другой человек"]),
               G("Je t’explique pour que tu ___ .", "comprendre · subjonctif", "comprennes")],
        "rule": "Когда pour + инфинитив, а когда pour que + subjonctif? Ответь одной строкой.",
        "model": "Если субъект тот же — pour / afin de + инфинитив (je travaille pour gagner de l’argent). Если разные — pour que / afin que + subjonctif "
                 "(je travaille pour que mes enfants puissent étudier). Предлог после глагола учи вместе с глаголом: oublier de, essayer de, arrêter de, aider à, commencer à, réussir à.",
    },
    "theory": [
        th("Цель", "Pour / afin de + инфинитив — тот же субъект. Pour que / afin que + subjonctif — разные.",
           exs=[["Je parle lentement pour être comprise.", "Я говорю медленно, чтобы меня поняли."], ["Je parle lentement pour que tu comprennes.", "Я говорю медленно, чтобы ты поняла."]]),
        th("Глагол + de", "Перед инфинитивом.",
           table=[["oublier de", "забыть"], ["essayer de", "пытаться"], ["arrêter de", "перестать"], ["décider de", "решить"], ["conseiller à qqn de", "советовать кому-то"]]),
        th("Глагол + à", "Перед инфинитивом.",
           table=[["aider qqn à", "помочь кому-то"], ["commencer à", "начать"], ["réussir à", "суметь, получиться"], ["apprendre à", "учиться"], ["penser à", "не забыть, подумать о"]]),
        th("Без предлога", "Vouloir, pouvoir, devoir, aimer, préférer, aller + инфинитив: je veux partir, j’aime lire."),
    ],
    "topics": [topic("t-but-prep", "Pour que, oublier de, aider à",
                     ("Je t’appelle pour que tu … .", ["viennes", "viens", "venir"]),
                     ("N’oublie pas … fermer la porte.", ["de", "à", "—"]),
                     ("Je t’aiderai … déménager.", ["à", "de", "—"]))],
    "exercises": [
        Q("Je t’explique ___ tu comprennes.", ["pour que", "pour", "afin de", "parce que"]),
        Q("Je travaille ___ gagner de l’argent.", ["pour", "pour que", "afin que", "parce que"]),
        G("Parle plus fort pour qu’on t’___ .", "entendre · subjonctif", "entende"),
        G("Il économise afin ___ acheter une maison.", "afin + инфинитив", "d’"),
        G("N’oublie pas ___ fermer la porte.", "oublier + ?", "de"),
        G("Je t’aiderai ___ déménager.", "aider + ?", "à"),
        G("Elle a commencé ___ apprendre le russe.", "commencer + ?", "à"),
        G("J’ai arrêté ___ fumer.", "arrêter + ?", "de"),
        M("Соедини", [["essayer", "de faire"], ["réussir", "à faire"], ["penser", "à quelqu’un"], ["se souvenir", "de quelqu’un"]]),
        T("Я тебе звоню, чтобы ты не волновалась.", "Je t’appelle pour que tu ne t’inquiètes pas.", "Je te téléphone pour que tu ne t’inquiètes pas."),
        T("Я забыла купить хлеб.", "J’ai oublié d’acheter du pain.", "J’ai oublié d’acheter le pain."),
        O("Собери: «Я помогу тебе найти квартиру»", ["Je", "t’aiderai", "à trouver", "un appartement"], "Je t’aiderai à trouver un appartement."),
        Q("TCF · La mairie a créé des pistes cyclables ___ les habitants laissent leur voiture.", ["afin que", "afin de", "pour", "grâce à"]),
        P(3, "Совет с целью: je te conseille de… pour que tu… / afin de…", "Je te conseille d’acheter une carte de transport pour que tu puisses voyager moins cher",
          r"\b(pour que|pour qu'|afin de|afin d'|afin que|afin qu')", "pour que / afin de", words=(8, 22)),
        P(5, "Что вы сделаете вместе: on ira… pour que tu découvres… / j’ai hâte que…", "Le premier week-end, on ira à la montagne pour que tu découvres la région",
          r"\b(hâte|pour) (que|qu')", "pour que / j’ai hâte que + subjonctif", words=(8, 22)),
    ],
    "sprint": [
        Q("Je te prête ma voiture pour que tu ___ venir.", ["puisses", "peux", "pourras", "pourrais"]),
        Q("Elle étudie ___ devenir médecin.", ["pour", "pour que", "afin que", "parce qu’"]),
        Q("N’oublie pas ___ m’appeler.", ["de", "à", "pour", "en"]),
        Q("Il a réussi ___ trouver un travail.", ["à", "de", "pour", "en"]),
        Q("J’essaie ___ comprendre.", ["de", "à", "pour", "en"]),
        Q("Parle lentement afin qu’ils ___ .", ["comprennent", "comprendront", "comprenaient", "comprendre"]),
        Q("Je suis contente que tu ___ venue.", ["sois", "es", "seras", "étais"]),
        Q("Je ne pense pas qu’il ___ raison.", ["ait", "a", "aura", "avait"]),
        Q("Il faut que nous ___ prudents.", ["soyons", "sommes", "serons", "serions"]),
        Q("Si j’avais eu de l’argent, j’___ cette maison.", ["aurais acheté", "avais acheté", "achèterais", "achetais"]),
    ],
    "wtext": {
        "intro": "Разбор образца: так Том пишет части 2 и 3. Замени подчёркнутые детали своими.",
        "model": "Avant de partir, il faut que tu [fasses ta demande de logement]. Je t’aiderai à [ouvrir un compte en banque] pour que tu [puisses recevoir ta bourse].",
        "micro": [
            P(2, "Деталь 1: что сделать до приезда — il faut que tu… / n’oublie pas de…", "N’oublie pas de réserver ton billet de train",
              r"\b(faut|faudrait) (que|qu')|\boublie pas (de|d')", "il faut que / n’oublie pas de", words=(5, 16)),
            P(3, "Деталь 2: чем ты поможешь — je t’aiderai à…", "Je t’aiderai à trouver une colocation", r"\baiderai à ", "je t’aiderai à + инфинитив", words=(4, 14)),
        ],
    },
    "wrap": {"task": "Доделай недоделанное или перечитай письмо Тома и свой каркас вслух.",
             "can": ["сказать о цели: pour + инфинитив, pour que + subjonctif", "запомнить предлог с глаголом: oublier de, aider à", "узнать в письме 5 частей текста недели"]},
})

# ================================================================ 18.12 · урок 6.5 · TCF-день
DAYS.append({
    "date": "2026-12-18", "type": "учебный", "unit": 6, "lesson": "6.5", "minutes": 210,
    "topic": "TCF-день: серия № 13 и итог недели",
    "steps": tcf_day_steps(13, tv5b1("société", "Потом придумай одну фразу « Il faudrait que la société… » о теме видео."),
                           listen("qyT269VhDeA", "E10 L’expérience de Milgram", "innerFrench", "32:27",
                                  "1. Слушай первые 15 минут с французскими субтитрами: в чём состоял эксперимент? Перескажи себе тремя фразами. "
                                  "2. Выпиши 2 фразы с il faut, on doit или obéir. 3. По желанию: скажи вслух, что ты сделала бы на месте участника: Si j’avais été…")),
    "warmup": [
        G("Je t’explique pour que tu ___ .", "comprendre · subjonctif", "comprennes"),
        G("N’oublie pas ___ m’appeler.", "oublier + ?", "de"),
        G("Je t’aiderai ___ déménager.", "aider + ?", "à"),
        G("Il faut que vous ___ patients.", "être · subjonctif", "soyez"),
        G("Je suis ravie que tu ___ venir.", "pouvoir · subjonctif", "puisses"),
    ],
    "exercises": [
        Q("Il faut que tu ___ ce formulaire.", ["remplisses", "remplis", "rempliras", "remplirais"]),
        Q("Je veux que vous ___ à l’heure.", ["soyez", "êtes", "serez", "seriez"]),
        G("Je suis triste qu’elle ___ partie.", "être · subjonctif", "soit"),
        G("Je ne crois pas qu’il ___ la réponse.", "savoir · subjonctif", "sache"),
        G("Je crois qu’il ___ la réponse.", "savoir · индикатив", "sait"),
        G("Je lui explique pour qu’il ___ .", "comprendre · subjonctif", "comprenne"),
        G("Il a oublié ___ fermer la fenêtre.", "oublier + ?", "de"),
        G("Elle m’a aidée ___ porter les valises.", "aider + ?", "à"),
        G("Bien qu’il ___ malade, il travaille.", "être · subjonctif", "soit"),
        T("Нужно, чтобы ты пришла завтра.", "Il faut que tu viennes demain."),
        D("Je suis contente que tu viennes vivre à Lyon."),
        O("Собери: «Я хочу, чтобы ты знала правду»", ["Je veux", "que", "tu saches", "la vérité"], "Je veux que tu saches la vérité."),
    ],
    "sprint": [
        Q("Il faut que j’___ à la poste.", ["aille", "vais", "irai", "irais"]),
        Q("Je doute qu’elle ___ d’accord.", ["soit", "est", "sera", "serait"]),
        Q("Je suis sûre qu’elle ___ d’accord.", ["sera", "soit", "sois", "soient"]),
        Q("Mes parents veulent que je ___ médecin.", ["devienne", "deviens", "deviendrai", "devenais"]),
        Q("J’ai peur qu’il ne ___ pas.", ["vienne", "vient", "viendra", "venait"]),
        Q("Il est parti tôt ___ être à l’heure.", ["pour", "pour qu’", "afin qu’", "parce qu’"]),
        Q("Elle a commencé ___ pleurer.", ["à", "de", "pour", "en"]),
        Q("Si tu m’avais écoutée, tu ___ moins fatiguée.", ["serais", "aurais", "étais", "seras"]),
        Q("___ la grève, je suis venue à pied.", ["À cause de", "Grâce à", "Parce que", "Bien que"]),
        Q("J’aurais ___ te le dire.", ["dû", "du", "devoir", "dûe"]),
    ],
    "wtext": {
        "intro": "Перед субботой: прощание в письме.",
        "micro": [P(5, "Микрозадание: прощание — j’ai hâte que tu… / j’ai hâte de…", "J’ai hâte que tu sois là, à très vite",
                    r"\bhâte (que|qu'|de|d')", "j’ai hâte que + subjonctif / j’ai hâte de", words=(5, 16))],
    },
    "wrap": {"task": "Доделай недоделанное. Вопросы серии, где ошиблась, — в карточки.",
             "can": ["сделать «структуры языка» и чтение TCF на время", "разобрать свои ошибки и превратить их в карточки"]},
})

# ================================================================ 19.12 · урок 6.6 · финал юнита
CHEVRE_Q = {
    "gloss": [["une chèvre", "коза"], ["un chroniqueur", "газетный хроникёр"], ["le loup", "волк"], ["la corde", "верёвка"], ["l’étable", "хлев"],
              ["la montagne", "гора"], ["un chamois", "серна"], ["brouter", "щипать траву"], ["se battre", "драться"], ["l’aube", "рассвет"],
              ["têtu", "упрямый"], ["s’ennuyer", "скучать"]],
    "quiz": [
        C("Что предлагают поэту Гренгуару?", ["место хроникёра в парижской газете", "дом в горах", "козу"]),
        C("Что случилось с козами господина Сегена до Бланкетты?", ["они убегали в горы, и их съедал волк", "их продали", "они заболели"]),
        C("Почему Бланкетта захотела уйти?", ["ей было тесно на привязи, она хотела свободы", "её плохо кормили", "хозяин был злой"]),
        C("Что сделал господин Сеген, чтобы она не ушла?", ["запер её в хлеву", "продал её", "отвёл её к соседу"]),
        C("Как она сбежала?", ["через окно, которое хозяин забыл закрыть", "через дверь", "её выпустил Гренгуар"]),
        C("Чем кончилась история?", ["Бланкетта всю ночь дралась с волком, а на рассвете он её съел", "она вернулась домой", "волк убежал"]),
    ],
}

DAYS.append({
    "date": "2026-12-19", "type": "финал", "unit": 6, "lesson": "6.6", "minutes": 120,
    "topic": "Финал юнита: письмо-совет, Доде, Lupin",
    "steps": final_steps("120–150",
                         dict({"title": "Daudet, « La chèvre de M. Seguin »", "book": "Доде, « Lettres de mon moulin »", "part": "рассказ целиком",
                               "url": CHEVRE, "label": "Открыть текст (Wikisource)",
                               "task": "Это тоже письмо-совет: рассказчик уговаривает друга-поэта Гренгуара согласиться на место в газете — и рассказывает ему историю козочки, "
                                       "которая хотела свободы. После чтения ответь себе одной фразой: Il faut que Gringoire… — с subjonctif."}, **CHEVRE_Q),
                         6, "Лови советы и приказы: il faut que…, je veux que… — выпиши 5 фраз в поле ниже."),
    "wtext": {
        "intro": "Сайт собрал твои куски за неделю в черновик. Доведи письмо до 120–150 слов: приветствие, что сделать до приезда, советы на месте, чего избегать, "
                 "что вы сделаете вместе. Потом скопируй запрос для Claude, исправь 3 места, которые он отметит, и прочитай письмо вслух.",
        "checklist": ["приветствие и радость: je suis contente que tu viennes", "до приезда: il faut que tu… (минимум 2 совета)",
                      "на месте: je te conseille de… / il vaut mieux que…", "чего избегать: il ne faut pas que tu…",
                      "цель: pour que + subjonctif или afin de", "эмоция или сомнение: j’ai peur que… / je ne pense pas que…",
                      "вместе: on ira… / j’ai hâte que…", "прощание: Bises, À très vite", "от 120 до 150 слов"],
    },
    "wrap": {"task": "Итог юнита. Отметь, что получается. Что не получается — повторится спиралью в следующих юнитах.",
             "unit": True, "can": ["прочитать своё письмо вслух без запинок"]},
})

# Перевод фразы после ответа (разминка, упражнения, спринт); ключ — full_sentence() из sentences.py.
TR = {
    "Il faut que tu fasses tes devoirs.": "Тебе нужно сделать уроки.",
    "Il faut que nous soyons à l’heure.": "Нам нужно прийти вовремя.",
    "Il faut qu’elle lise ce document.": "Ей нужно прочитать этот документ.",
    "Il ne faut pas que vous partiez trop tard.": "Вам не стоит выходить слишком поздно.",
    "Il faut que j’aie un rendez-vous.": "Мне нужно записаться на приём.",
    "Il faut que tu viennes.": "Тебе нужно прийти.",
    "Il ne faut pas que tu t’inquiètes.": "Не надо волноваться.",
    "Pour obtenir le visa, il faut que vous fournissiez un justificatif de domicile.": "Для получения визы вам нужно предоставить подтверждение адреса.",
    "Il faut que tu sois patiente.": "Тебе нужно быть терпеливой.",
    "Il faut que nous partions ce soir.": "Нам нужно уехать сегодня вечером.",
    "Il faut qu’ils fassent leurs devoirs.": "Им нужно сделать уроки.",
    "Il faut que j’aie le temps.": "Мне нужно, чтобы было время.",
    "Il faut que vous disiez la vérité.": "Вам нужно сказать правду.",
    "Il faut qu’elle lise ce livre.": "Ей нужно прочитать эту книгу.",
    "Si tu m’avais appelée, je serais venue te chercher.": "Если бы ты мне позвонила, я бы за тобой приехала.",
    "Je l’aime, même s’il est un peu égoïste.": "Я его люблю, хотя он немного эгоист.",
    "Elle a dit qu’elle viendrait le lendemain.": "Она сказала, что придёт на следующий день.",
    "Il faut que je fasse mes devoirs.": "Мне нужно сделать уроки.",
    "Il ne faut pas qu’il parte trop tard.": "Ему не стоит уходить слишком поздно.",
    "Il faut qu’on parle ensemble.": "Нам нужно поговорить.",
    "Je veux que tu viennes avec nous.": "Я хочу, чтобы ты пошла с нами.",
    "Je voudrais qu’il sache la vérité.": "Я хотела бы, чтобы он знал правду.",
    "Elle souhaite que ses enfants soient heureux.": "Она хочет, чтобы её дети были счастливы.",
    "J’aimerais que vous puissiez venir.": "Мне бы хотелось, чтобы вы смогли прийти.",
    "Mes parents veulent que j’aille à l’université.": "Родители хотят, чтобы я поступила в университет.",
    "Je préfère que nous partions demain.": "Я предпочитаю, чтобы мы уехали завтра.",
    "Je veux vivre en France.": "Я хочу жить во Франции.",
    "J’aimerais que tu sois là.": "Мне бы хотелось, чтобы ты была здесь.",
    "J’aimerais qu’il puisse venir.": "Мне бы хотелось, чтобы он смог приехать.",
    "La direction souhaite que tous les employés participent à la réunion.": "Руководство хочет, чтобы все сотрудники пришли на совещание.",
    "Je veux que tu saches la vérité.": "Я хочу, чтобы ты знала правду.",
    "Il faut que nous allions à la banque.": "Нам нужно сходить в банк.",
    "Elle voudrait que je sois plus patiente.": "Она хотела бы, чтобы я была терпеливее.",
    "J’aimerais que vous attendiez un peu.": "Мне бы хотелось, чтобы вы немного подождали.",
    "Je préfère partir seule.": "Я предпочитаю уехать одна.",
    "Il faut qu’ils aient de la patience.": "Им нужно набраться терпения.",
    "Je souhaite qu’il puisse venir.": "Я хочу, чтобы он смог прийти.",
    "Si nous étions arrivés plus tôt, nous l’aurions vu.": "Если бы мы пришли раньше, мы бы его увидели.",
    "Elle travaille alors que son mari ne fait rien.": "Она работает, тогда как её муж ничего не делает.",
    "Tu aurais pu m’aider !": "Могла бы мне и помочь!",
    "Il faut que nous allions à la gare.": "Нам нужно идти на вокзал.",
    "Je voudrais partir en vacances.": "Я хотела бы поехать в отпуск.",
    "Je suis contente que tu sois là.": "Я рада, что ты здесь.",
    "Je pense qu’il a raison.": "Думаю, он прав.",
    "J’ai peur qu’il soit trop tard.": "Боюсь, что уже слишком поздно.",
    "Je ne pense pas qu’elle puisse venir.": "Не думаю, что она сможет прийти.",
    "C’est dommage que vous deviez partir.": "Жаль, что вам нужно уходить.",
    "Je doute qu’ils sachent la réponse.": "Сомневаюсь, что они знают ответ.",
    "Je suis sûre qu’il viendra demain.": "Я уверена, что он придёт завтра.",
    "Bien qu’il fasse froid, nous sortons.": "Хотя холодно, мы выходим.",
    "C’est dommage que tu ne puisses pas venir.": "Жаль, что ты не можешь прийти.",
    "Bien que le projet soit coûteux, la mairie l’a accepté.": "Хотя проект дорогой, мэрия его одобрила.",
    "Je suis ravie que vous soyez venus.": "Я очень рада, что вы пришли.",
    "Je crois qu’il est malade.": "По-моему, он болен.",
    "Je ne crois pas qu’il soit malade.": "Не думаю, что он болен.",
    "J’ai peur que nous soyons en retard.": "Боюсь, что мы опоздаем.",
    "C’est dommage qu’elle ne soit pas là.": "Жаль, что её нет.",
    "Bien qu’elle soit fatiguée, elle travaille.": "Хотя она устала, она работает.",
    "Je veux que tu voies ce film.": "Я хочу, чтобы ты посмотрела этот фильм.",
    "Il faut que vous preniez votre passeport.": "Вам нужно взять паспорт.",
    "Si j’avais eu le temps, je serais venue.": "Если бы у меня было время, я бы пришла.",
    "Malgré ses efforts, il a raté l’examen.": "Несмотря на все старания, он провалил экзамен.",
    "Je ne pense pas qu’il puisse venir.": "Не думаю, что он сможет прийти.",
    "Il vaut mieux que tu partes maintenant.": "Тебе лучше уйти сейчас.",
    "Je t’explique pour que tu comprennes.": "Я тебе объясняю, чтобы ты поняла.",
    "Je travaille pour gagner de l’argent.": "Я работаю, чтобы зарабатывать деньги.",
    "Parle plus fort pour qu’on t’entende.": "Говори громче, чтобы тебя услышали.",
    "Il économise afin d’acheter une maison.": "Он копит, чтобы купить дом.",
    "N’oublie pas de fermer la porte.": "Не забудь закрыть дверь.",
    "Je t’aiderai à déménager.": "Я помогу тебе переехать.",
    "Elle a commencé à apprendre le russe.": "Она начала учить русский.",
    "J’ai arrêté de fumer.": "Я бросила курить.",
    "Je t’aiderai à trouver un appartement.": "Я помогу тебе найти квартиру.",
    "La mairie a créé des pistes cyclables afin que les habitants laissent leur voiture.": "Мэрия сделала велодорожки, чтобы жители оставляли машины дома.",
    "Je te prête ma voiture pour que tu puisses venir.": "Я одолжу тебе машину, чтобы ты смогла приехать.",
    "Elle étudie pour devenir médecin.": "Она учится, чтобы стать врачом.",
    "N’oublie pas de m’appeler.": "Не забудь мне позвонить.",
    "Il a réussi à trouver un travail.": "Ему удалось найти работу.",
    "J’essaie de comprendre.": "Я пытаюсь понять.",
    "Parle lentement afin qu’ils comprennent.": "Говори медленно, чтобы они поняли.",
    "Je suis contente que tu sois venue.": "Я рада, что ты пришла.",
    "Je ne pense pas qu’il ait raison.": "Не думаю, что он прав.",
    "Il faut que nous soyons prudents.": "Нам нужно быть осторожными.",
    "Si j’avais eu de l’argent, j’aurais acheté cette maison.": "Если бы у меня были деньги, я бы купила этот дом.",
    "Il faut que vous soyez patients.": "Вам нужно набраться терпения.",
    "Je suis ravie que tu puisses venir.": "Я очень рада, что ты сможешь прийти.",
    "Il faut que tu remplisses ce formulaire.": "Тебе нужно заполнить эту анкету.",
    "Je veux que vous soyez à l’heure.": "Я хочу, чтобы вы пришли вовремя.",
    "Je suis triste qu’elle soit partie.": "Мне грустно, что она уехала.",
    "Je ne crois pas qu’il sache la réponse.": "Не думаю, что он знает ответ.",
    "Je crois qu’il sait la réponse.": "Думаю, он знает ответ.",
    "Je lui explique pour qu’il comprenne.": "Я ему объясняю, чтобы он понял.",
    "Il a oublié de fermer la fenêtre.": "Он забыл закрыть окно.",
    "Elle m’a aidée à porter les valises.": "Она помогла мне донести чемоданы.",
    "Bien qu’il soit malade, il travaille.": "Хотя он болен, он работает.",
    "Je suis contente que tu viennes vivre à Lyon.": "Я рада, что ты переезжаешь в Лион.",
    "Il faut que j’aille à la poste.": "Мне нужно сходить на почту.",
    "Je doute qu’elle soit d’accord.": "Сомневаюсь, что она согласится.",
    "Je suis sûre qu’elle sera d’accord.": "Я уверена, что она согласится.",
    "Mes parents veulent que je devienne médecin.": "Родители хотят, чтобы я стала врачом.",
    "J’ai peur qu’il ne vienne pas.": "Боюсь, что он не придёт.",
    "Il est parti tôt pour être à l’heure.": "Он вышел рано, чтобы успеть вовремя.",
    "Elle a commencé à pleurer.": "Она заплакала.",
    "Si tu m’avais écoutée, tu serais moins fatiguée.": "Если бы ты меня послушала, ты бы так не устала.",
    "À cause de la grève, je suis venue à pied.": "Из-за забастовки я пришла пешком.",
    "J’aurais dû te le dire.": "Надо было тебе это сказать.",
}
