# -*- coding: utf-8 -*-
"""Январь, неделя 2: юнит 9 « Concevoir un objet » (11–16.01).

Полные дни по 210 минут: лексика проекта, серии TCF 6–10 и подкасты о дизайне (France Culture, Cité du design, ENSCI).
Тексты уроков написаны для уроков. Идентификаторы — ключи прогресса: только дописывать в конец.
"""
from jan_common import (V, P, Q, VF, C, T, Qt, Ot, Dt, IK, WIKI, lesson, final_day, tcf_series, fc, ext, film, sunday)  # noqa: F401
from jan_w1 import WORDS as W_PREV

UNIT = {
    "id": 9, "name": "Concevoir un objet",
    "situation": "Как рождается предмет: рассказать о своём проекте — от потребности и скетчей до прототипа, тестов, производства и экодизайна.",
    "can": [
        "назвать этапы проекта: le brief, le cahier des charges, la maquette, le prototype",
        "говорить об эргономике и пользователе: l’usager, la prise en main, intuitif",
        "описать рисунок, чертёж, CAO и 3D-печать",
        "объяснить, как вещь производится: en série, à la main, le moulage",
        "говорить об экодизайне: le cycle de vie, réparable, un biomatériau",
        "написать пост о своём проекте на 120–150 слов — письменное задание 2 формата TCF",
    ],
    "task": "Sur votre blog, vous racontez un projet d’objet que vous avez conçu : le besoin de départ, vos recherches, le prototype, "
            "les problèmes rencontrés pendant les tests et le résultat final. (120–150 mots)",
    "min": 120, "max": 150, "tcf": 2, "level": "B1, цель — B2",
    "grammar": "лексика проекта и производства, passé composé и imparfait, plus-que-parfait, pour que + subjonctif, причина и следствие (car, donc, parce que), conditionnel для планов",
    "parts": [
        {"n": 1, "fr": "Le besoin", "ru": "какая была проблема в начале"},
        {"n": 2, "fr": "Les recherches", "ru": "наблюдения, скетчи, направления"},
        {"n": 3, "fr": "Le prototype", "ru": "макет, CAO, печать, версии"},
        {"n": 4, "fr": "Les tests", "ru": "что не работало и что изменила"},
        {"n": 5, "fr": "Le résultat", "ru": "что получилось и что дальше"},
    ],
}

DAYS = []

# ================================================================ 11.01 · урок 9.1 · проектный процесс
D91, W91 = lesson(
    "2027-01-11", 9, "9.1", "full", "Проектный процесс",
    [("Начало проекта", [
        V("un projet", "проект", "Ce projet a duré six mois.", "Этот проект длился шесть месяцев."),
        V("un besoin", "потребность", "Tout commence par un besoin réel.", "Всё начинается с реальной потребности."),
        V("le brief", "бриф, задание", "Le client nous a envoyé le brief lundi.", "Клиент прислал нам бриф в понедельник."),
        V("le cahier des charges", "техническое задание", "Le cahier des charges impose un prix de 30 euros maximum.", "Техзадание требует цену не больше 30 евро."),
        V("une contrainte", "ограничение", "Le prix est la contrainte principale.", "Цена — главное ограничение."),
        V("un objectif", "цель", "L’objectif est de réduire le poids de l’objet.", "Цель — уменьшить вес предмета."),
        V("une étape", "этап", "La première étape, c’est l’observation.", "Первый этап — наблюдение."),
    ]), ("Поиск идей", [
        V("la recherche", "исследование, поиск", "La phase de recherche a pris trois semaines.", "Этап исследования занял три недели."),
        V("une piste", "направление, вариант", "Nous avons exploré trois pistes différentes.", "Мы исследовали три разных направления.", form="pistes"),
        V("un concept", "концепция", "Le concept est simple : une lampe qui se plie.", "Концепция простая: лампа, которая складывается."),
        V("une esquisse", "эскиз", "Elle a fait une esquisse en cinq minutes.", "Она сделала эскиз за пять минут."),
        V("un croquis", "набросок, скетч", "Je fais toujours un croquis avant de modéliser.", "Я всегда делаю скетч перед моделированием."),
        V("une planche de tendances", "мудборд", "La planche de tendances montre l’ambiance du projet.", "Мудборд показывает настроение проекта."),
    ]), ("Макет и прототип", [
        V("une maquette", "макет", "On a fait une maquette en carton.", "Мы сделали макет из картона."),
        V("le carton", "картон", "Le carton est parfait pour les premières maquettes.", "Картон идеален для первых макетов."),
        V("un prototype", "прототип", "Le prototype est prêt pour les tests.", "Прототип готов к тестам."),
        V("une itération", "итерация", "Après quatre itérations, la poignée est enfin confortable.", "После четырёх итераций ручка наконец удобная.", form="itérations"),
        V("une version", "версия", "La deuxième version est plus légère.", "Вторая версия легче."),
    ]), ("Глаголы проекта", [
        V("concevoir", "проектировать, разрабатывать", "Elle a conçu cette chaise pour les enfants.", "Она спроектировала этот стул для детей.", form="conçu"),
        V("la conception", "проектирование, разработка", "La conception du produit a pris un an.", "Разработка продукта заняла год."),
        V("tester", "тестировать", "On va tester le prototype avec des utilisateurs.", "Мы протестируем прототип с пользователями."),
        V("améliorer", "улучшать", "Les tests nous aident à améliorer l’objet.", "Тесты помогают нам улучшить предмет."),
        V("valider", "утверждать, одобрять", "Le client a validé la troisième version.", "Клиент утвердил третью версию.", form="validé"),
        V("une solution", "решение", "Nous avons trouvé une solution simple.", "Мы нашли простое решение."),
        V("abandonner", "отказаться (от)", "Nous avons abandonné cette idée : trop chère.", "Мы отказались от этой идеи: слишком дорого.", form="abandonné"),
    ])],
    {"title": "Les étapes d’un projet de design",
     "who": "Страница школы дизайна для абитуриентов. Написана для урока.",
     "pre": C("« Les étapes d’un projet de design ». Что в тексте?", ["как рождается предмет: этапы проекта", "история одной компании", "советы по рисованию", "список школ дизайна"]),
     "text": "Comment naît un objet ? Tout commence par un besoin : par exemple, les étudiants n’ont pas de place pour ranger leurs vélos. Le client écrit un brief, "
             "puis le designer rédige un cahier des charges avec les contraintes : prix, matériaux, délais. Vient ensuite la recherche : on observe les utilisateurs, "
             "on fait une planche de tendances et des dizaines de croquis. On explore plusieurs pistes, puis on en choisit une. Ensuite, on fabrique une maquette en "
             "carton pour comprendre les volumes, et enfin un prototype qui fonctionne. Le prototype est testé, puis amélioré : il faut souvent cinq ou six itérations "
             "avant que le client valide le projet. Concevoir un objet, ce n’est donc pas dessiner une belle image : c’est trouver une solution.",
     "ru": "Как рождается предмет? Всё начинается с потребности: например, студентам негде хранить велосипеды. Клиент пишет бриф, потом дизайнер составляет техзадание "
           "с ограничениями: цена, материалы, сроки. Затем идёт исследование: наблюдают за пользователями, делают мудборд и десятки скетчей. Изучают несколько направлений, "
           "потом выбирают одно. Затем делают макет из картона, чтобы понять объёмы, и наконец работающий прототип. Прототип тестируют, потом улучшают: часто нужно пять-шесть "
           "итераций, прежде чем клиент утвердит проект. Так что проектировать предмет — это не нарисовать красивую картинку, а найти решение.",
     "quiz": [
         Q("Qui rédige le cahier des charges ?", ["le designer", "le client", "les étudiants", "l’usine"]),
         Q("À quoi sert la maquette en carton ?", ["à comprendre les volumes", "à vendre le produit", "à tester les matériaux définitifs", "à remplacer le prototype"]),
         Q("Combien d’itérations faut-il souvent ?", ["cinq ou six", "une seule", "deux", "plus de vingt"]),
         VF("Le designer choisit une seule piste dès le début.", 1),
         VF("Le prototype est testé avant la validation.", 0),
         VF("Ce projet de rangement pour vélos a été réalisé.", 2),
     ],
     "hunt": ["besoin", "brief", "cahier", "contraintes", "recherche", "croquis", "pistes", "maquette", "carton", "prototype", "testé", "amélioré", "itérations",
              "valide", "concevoir", "solution"],
     "chunks": [["tout commence par", "всё начинается с"], ["rédiger", "составлять (текст)"], ["les délais", "сроки"], ["vient ensuite", "затем идёт"],
                ["des dizaines de", "десятки"], ["ce n’est donc pas…, c’est…", "так что это не…, а…"]]},
    "этапы проекта",
    prev=W_PREV, pool=W_PREV,
    extra=[
        T("Мы сделали макет из картона.", "Nous avons fait une maquette en carton.", "On a fait une maquette en carton.", "Nous avons fabriqué une maquette en carton."),
        T("Клиент утвердил прототип.", "Le client a validé le prototype."),
        Qt("TCF · Avant de fabriquer le prototype, le designer fait des ___ à la main.", ["croquis", "itérations", "contraintes", "solutions"],
           "Прежде чем сделать прототип, дизайнер делает скетчи от руки."),
        Dt("Le cahier des charges fixe le prix et les délais.", "Техзадание определяет цену и сроки."),
        Ot("Собери: «Мы исследовали три направления»", ["Nous", "avons exploré", "trois", "pistes"], "Nous avons exploré trois pistes.", "Мы исследовали три направления."),
    ],
    pieces=[P(1, "Потребность: две фразы — какая проблема была в начале проекта. Au départ, il y avait un problème : …",
              "Au départ, il y avait un problème : mes amis n'avaient pas de place pour leurs plantes. J'ai voulu trouver une solution",
              r"\b(besoin|problème|manquait|n'avai(t|ent) pas|il n'y avait)", "un besoin / un problème / il n’y avait pas de…", words=(10, 35))],
    grammar=[
        Qt("Quand j’ai commencé le projet, je ne ___ rien sur les matériaux.", ["savais", "ai su", "saurai", "sache"], "Когда я начала проект, я ничего не знала о материалах."),
        Qt("Le client avait déjà ___ le brief quand nous sommes arrivés.", ["envoyé", "envoyer", "envoie", "envoyant"], "Клиент уже отправил бриф, когда мы пришли."),
        Qt("Je fais une maquette pour que le client ___ le volume.", ["comprenne", "comprend", "comprendra", "comprendrait"], "Я делаю макет, чтобы клиент понял объём."),
        Qt("Nous avons abandonné cette piste ___ elle était trop chère.", ["parce qu’", "donc", "pour qu’", "afin qu’"],
           "Мы отказались от этого направления, потому что оно было слишком дорогим."),
    ],
    wtext={"intro": "Новый юнит — новый текст: в блоге ты рассказываешь о предмете, который ты спроектировала (настоящий учебный проект или придуманный): "
                    "потребность, поиск, прототип, тесты, результат. Задание 2 TCF, 120–150 слов, в прошедших временах.",
           "micro": [P(2, "Микрозадание: поиск идей — что ты сделала сначала: J’ai d’abord fait des croquis / J’ai exploré trois pistes…",
                       "J'ai d'abord observé mes amis. Ensuite, j'ai fait une vingtaine de croquis et j'ai exploré trois pistes",
                       r"\b(croquis|esquisses?|pistes?|recherches?|maquettes?|planche de tendances|moodboard)\b", "croquis / pistes / recherches", words=(10, 35))]},
    wrap={"task": "Доделай недоделанное. Расскажи вслух этапы любого своего проекта (даже графического): d’abord le brief, puis…",
          "can": ["назвать этапы проекта: le brief, la recherche, le croquis, la maquette, le prototype", "говорить об ограничениях и цели: une contrainte, le cahier des charges",
                  "рассказать, как проект менялся: une itération, améliorer, valider, abandonner"]},
    tcf=tcf_series(6, 60, "Все три части: «Structure de la langue», «Compréhension écrite» и «Compréhension orale». Без словаря, с таймером. "
                          "Потом запиши результат, а слова, из-за которых ошиблась, добавь в журнал ниже."),
    listening=[fc("a-voix-nue/de-la-marne-a-berlin-s-echapper-3546138", "matali crasset : « De la Marne à Berlin, s’échapper »", "À voix nue", "29 мин",
                  "Первый выпуск серии: детство и учёба дизайнера. 1. Запиши, где она училась и что её поразило. 2. Выпиши 3 слова о проекте или учёбе. "
                  "3. По желанию: перескажи вслух 3 факта.")],
    links=[["Ikonet: письменные принадлежности", IK + "communications-et-bureautique/communications/instruments-ecriture.php"],
           ["Ikonet: офис", IK + "communications-et-bureautique/bureautique/bureau.php"]],
    intro="Новая неделя — полные дни: 210 минут, серии TCF 6–10 и подкаст о дизайне каждый день.",
    start=True)
DAYS.append(D91)

# ================================================================ 12.01 · урок 9.2 · эргономика
D92, W92 = lesson(
    "2027-01-12", 9, "9.2", "full", "Эргономика и пользователь",
    [("Пользователь", [
        V("l’utilisateur", "пользователь", "Il faut penser d’abord à l’utilisateur.", "Сначала нужно думать о пользователе.", g="m"),
        V("l’usager", "пользователь (услуги, транспорта)", "Les usagers du métro trouvent les sièges inconfortables.", "Пассажиры метро считают сиденья неудобными.", g="m", form="usagers"),
        V("l’usage", "использование, применение", "Cet objet a plusieurs usages.", "У этого предмета несколько применений.", g="m", form="usages"),
        V("le public visé", "целевая аудитория", "Le public visé, ce sont les personnes âgées.", "Целевая аудитория — пожилые люди."),
        V("une personne âgée", "пожилой человек", "Une personne âgée doit pouvoir ouvrir ce pot facilement.", "Пожилой человек должен легко открыть эту банку."),
        V("le handicap", "инвалидность, ограничение возможностей", "Le design doit tenir compte du handicap.", "Дизайн должен учитывать инвалидность."),
        V("accessible", "доступный", "Le bouton est accessible à tous.", "Кнопка доступна всем."),
    ]), ("Эргономика", [
        V("l’ergonomie", "эргономика", "L’ergonomie de cette souris est excellente.", "Эргономика этой мышки отличная.", g="f"),
        V("ergonomique", "эргономичный", "J’ai acheté un clavier ergonomique.", "Я купила эргономичную клавиатуру."),
        V("la prise en main", "удобство в руке, освоение", "La prise en main est immédiate.", "Освоиться можно сразу."),
        V("la posture", "поза, осанка", "Une bonne chaise améliore la posture.", "Хороший стул улучшает осанку."),
        V("le geste", "движение, жест", "Le geste d’ouverture doit être simple.", "Движение для открывания должно быть простым."),
        V("confortable", "удобный", "Ce siège est confortable même après trois heures.", "Это сиденье удобно даже через три часа."),
        V("intuitif / intuitive", "интуитивный", "L’interface est intuitive : pas besoin de mode d’emploi.", "Интерфейс интуитивный: инструкция не нужна.", form="intuitive"),
        V("pratique", "практичный, удобный", "Ce sac est très pratique pour le vélo.", "Эта сумка очень удобна для велосипеда."),
        V("la sécurité", "безопасность", "La sécurité des enfants est la priorité.", "Безопасность детей — главное."),
    ]), ("Тело", [
        V("le poignet", "запястье", "Cette position fatigue le poignet.", "Это положение утомляет запястье."),
        V("le dos", "спина", "J’ai mal au dos après une journée au bureau.", "У меня болит спина после дня в офисе."),
    ]), ("Действия с предметом", [
        V("saisir", "схватить, взять", "On doit pouvoir saisir l’objet d’une seule main.", "Предмет должно быть можно взять одной рукой."),
        V("manipuler", "обращаться (с предметом)", "Les enfants manipulent les pièces sans danger.", "Дети безопасно обращаются с деталями.", form="manipulent"),
        V("tenir", "держать", "Je tiens le stylo entre deux doigts.", "Я держу ручку двумя пальцами.", form="tiens"),
        V("ranger", "убирать, хранить", "On peut ranger la lampe dans un tiroir.", "Лампу можно убрать в ящик."),
        V("transporter", "переносить, перевозить", "Ce tabouret se transporte facilement.", "Этот табурет легко переносить.", form="transporte"),
        V("s’adapter à", "приспосабливаться к", "Le siège s’adapte à la taille de l’enfant.", "Сиденье подстраивается под рост ребёнка.", form="s’adapte"),
    ])],
    {"title": "Un couteau pour toutes les mains",
     "who": "Статья из журнала о дизайне. Написана для урока.",
     "pre": C("« Un couteau pour toutes les mains ». О чём статья?", ["о ноже, удобном для всех", "о кулинарном конкурсе", "о заводе ножей", "о безопасности на кухне"]),
     "text": "Ouvrir un pot, couper du pain : ces gestes simples sont difficiles pour une personne âgée ou pour quelqu’un qui a mal au poignet. Une jeune designer "
             "nantaise a donc conçu un couteau différent. Le manche est épais et légèrement courbé : on le saisit avec toute la main, sans forcer sur le poignet. "
             "La lame est protégée quand on range le couteau. « Au début, je dessinais pour moi. Puis j’ai observé de vrais utilisateurs, et j’ai compris que "
             "l’ergonomie, c’est d’abord écouter », explique-t-elle. Après des tests avec trente usagers, le couteau est devenu plus confortable et plus intuitif : "
             "la prise en main est immédiate. Un objet accessible n’est pas un objet triste : il est aussi beau et pratique pour tout le monde.",
     "ru": "Открыть банку, отрезать хлеб: эти простые движения трудны для пожилого человека или для того, у кого болит запястье. Поэтому молодая дизайнер из Нанта "
           "спроектировала необычный нож. Рукоятка толстая и слегка изогнутая: её обхватывают всей рукой, не нагружая запястье. Лезвие защищено, когда нож убирают. "
           "«Сначала я рисовала для себя. Потом я понаблюдала за настоящими пользователями и поняла, что эргономика — это прежде всего слушать», — объясняет она. "
           "После тестов с тридцатью пользователями нож стал удобнее и понятнее: им сразу удобно пользоваться. Доступный предмет — не грустный предмет: он красив "
           "и удобен для всех.",
     "quiz": [
         Q("Pour qui ce couteau a-t-il été conçu d’abord ?", ["pour les personnes qui ont du mal à tenir les objets", "pour les chefs cuisiniers", "pour les enfants", "pour les designers"]),
         Q("Comment est le manche ?", ["épais et légèrement courbé", "fin et droit", "en métal brillant", "très long"]),
         Q("Qu’a compris la designer ?", ["que l’ergonomie, c’est d’abord écouter", "qu’il faut dessiner pour soi", "qu’un objet accessible est triste", "que les tests ne servent à rien"]),
         VF("Le couteau a été testé avec trente personnes.", 0),
         VF("Un objet accessible est forcément moins beau.", 1),
         VF("Le couteau est vendu en supermarché.", 2),
     ],
     "hunt": ["gestes", "âgée", "poignet", "saisit", "main", "range", "utilisateurs", "ergonomie", "usagers", "confortable", "intuitif", "prise", "accessible", "pratique"],
     "chunks": [["avoir mal à", "болеть (о части тела)"], ["sans forcer", "без усилия"], ["légèrement", "слегка"], ["au début…, puis…", "сначала…, потом…"],
                ["c’est d’abord", "это прежде всего"], ["pour tout le monde", "для всех"]]},
    "эргономика и пользователь",
    prev=W91, pool=W91,
    extra=[
        T("Этот стул удобный и практичный.", "Cette chaise est confortable et pratique."),
        T("Предмет должно быть можно взять одной рукой.", "On doit pouvoir saisir l’objet d’une seule main.", "Il faut pouvoir saisir l’objet d’une seule main.",
          "On doit pouvoir prendre l’objet d’une seule main."),
        Qt("TCF · On comprend tout de suite comment l’utiliser : l’objet est ___ .", ["intuitif", "encombrant", "fragile", "opaque"],
           "Сразу понятно, как им пользоваться: предмет интуитивный."),
        Dt("L’ergonomie, c’est d’abord observer les gestes des utilisateurs.", "Эргономика — это прежде всего наблюдать за движениями пользователей."),
        Ot("Собери: «Сиденье подстраивается под рост ребёнка»", ["Le siège", "s’adapte", "à la taille", "de l’enfant"], "Le siège s’adapte à la taille de l’enfant.",
           "Сиденье подстраивается под рост ребёнка."),
    ],
    pieces=[P(2, "Исследование: две фразы — за кем ты наблюдала и что поняла. J’ai observé… et j’ai compris que…",
              "J'ai observé des personnes âgées dans un café. J'ai compris que les tasses étaient trop lourdes pour elles",
              r"\b(observé|interrogé|écouté|rencontré|compris|remarqué)\b", "j’ai observé / j’ai compris que…", words=(10, 35))],
    grammar=[
        Qt("Le designer a observé les gestes que les usagers ___ chaque jour.", ["faisaient", "fassent", "faisant", "faire"],
           "Дизайнер наблюдал за движениями, которые пользователи делали каждый день."),
        Qt("Il faut que l’objet ___ accessible à tous.", ["soit", "est", "sera", "serait"], "Нужно, чтобы предмет был доступен всем."),
        Qt("___ tenir ce couteau, on n’a pas besoin de forcer.", ["Pour", "Pour que", "Afin qu’", "Parce que"], "Чтобы держать этот нож, не нужно прилагать усилий."),
        Qt("Elle m’a expliqué qu’elle ___ d’abord dessiné pour elle.", ["avait", "a eu", "aura eu", "aurait eu"], "Она объяснила мне, что сначала рисовала для себя."),
    ],
    wtext={"intro": "Сегодня в каркас — исследование (кусок в упражнениях) и что не работало у первого прототипа.",
           "micro": [P(4, "Микрозадание: что не работало у первого прототипа — imparfait: La poignée était trop… / Les utilisateurs ne comprenaient pas…",
                       "La poignée était trop fine et les utilisateurs ne comprenaient pas comment l'ouvrir",
                       r"\b(était|étaient|avait|avaient|n'arrivai(en)?t|ne comprenai(en)?t)\b", "imparfait: était trop… / ne comprenaient pas", words=(8, 30))]},
    wrap={"task": "Доделай недоделанное. Возьми в руку 3 предмета (чашку, ручку, телефон) и скажи вслух, удобны ли они и почему.",
          "can": ["говорить о пользователе: l’utilisateur, l’usager, le public visé", "оценить эргономику: confortable, intuitif, pratique, accessible",
                  "описать движения: saisir, tenir, manipuler, ranger"]},
    tcf=tcf_series(7, 60, "Все три части: «Structure de la langue», «Compréhension écrite» и «Compréhension orale». Без словаря, с таймером. "
                          "Потом запиши результат, а слова, из-за которых ошиблась, добавь в журнал ниже."),
    listening=[fc("a-voix-nue/philippe-starck-et-la-grande-industrie-7795598", "matali crasset : « Philippe Starck et la grande industrie »", "À voix nue", "29 мин",
                  "Работа у Филиппа Старка и массовое производство. 1. Запиши 3 факта о её работе со Старком. 2. Выпиши слова о пользователе и производстве "
                  "(usage, industrie, série…). 3. По желанию: скажи вслух, что ты поняла о его методе.")],
    links=[["Ikonet: сиденья", IK + "maison/ameublement-de-la-maison/sieges.php"],
           ["Ikonet: виды стульев", IK + "maison/ameublement-de-la-maison/chaise/exemples-de-chaises.php"]])
DAYS.append(D92)

# ================================================================ 13.01 · урок 9.3 · рисунок, CAO, 3D
D93, W93 = lesson(
    "2027-01-13", 9, "9.3", "full", "Рисунок, CAO и 3D-печать",
    [("Рисунок", [
        V("dessiner à main levée", "рисовать от руки", "J’aime dessiner à main levée dans le train.", "Я люблю рисовать от руки в поезде.", form="à main levée"),
        V("un carnet de croquis", "скетчбук", "J’ai toujours un carnet de croquis dans mon sac.", "У меня в сумке всегда скетчбук."),
        V("un crayon", "карандаш", "Je commence au crayon, puis je passe au stylo.", "Я начинаю карандашом, потом перехожу на ручку."),
        V("un feutre", "фломастер, маркер", "Les designers utilisent des feutres gris pour les ombres.", "Дизайнеры используют серые маркеры для теней.", form="feutres"),
        V("une perspective", "перспектива", "Le dessin en perspective montre l’objet en trois dimensions.", "Рисунок в перспективе показывает предмет в трёх измерениях."),
        V("un rendu", "рендер, визуализация", "Le rendu final est très réaliste.", "Финальный рендер очень реалистичный."),
    ]), ("Чертёж", [
        V("un dessin technique", "технический чертёж", "Le dessin technique indique toutes les dimensions.", "Технический чертёж показывает все размеры."),
        V("une vue de face", "вид спереди", "Sur la vue de face, on voit les deux tiroirs.", "На виде спереди видны два ящика."),
        V("une vue de dessus", "вид сверху", "La vue de dessus montre la forme ronde du plateau.", "Вид сверху показывает круглую форму столешницы."),
        V("une coupe", "разрез, сечение", "La coupe montre l’intérieur de la pièce.", "Разрез показывает деталь изнутри."),
        V("une cote", "размер на чертеже", "Il manque une cote sur ce plan.", "На этом чертеже не хватает размера."),
        V("un plan", "план, чертёж", "Le menuisier travaille à partir du plan.", "Столяр работает по чертежу."),
    ]), ("Компьютер", [
        V("la CAO", "САПР (автоматизированное проектирование)", "En CAO, on peut modifier l’objet en quelques clics.", "В САПР предмет можно изменить в несколько кликов."),
        V("un logiciel", "программа", "Ce logiciel de modélisation est gratuit.", "Эта программа для моделирования бесплатная."),
        V("modéliser", "моделировать", "Je modélise la poignée en 3D.", "Я моделирую ручку в 3D.", form="modélise"),
        V("la modélisation", "моделирование", "La modélisation prend plus de temps que le croquis.", "Моделирование занимает больше времени, чем скетч."),
        V("un fichier", "файл", "Envoie-moi le fichier avant midi.", "Пришли мне файл до полудня."),
    ]), ("3D-печать и станки", [
        V("une imprimante 3D", "3D-принтер", "L’imprimante 3D de l’école fonctionne toute la nuit.", "3D-принтер школы работает всю ночь."),
        V("imprimer", "печатать", "J’ai imprimé trois prototypes ce week-end.", "На выходных я напечатала три прототипа.", form="imprimé"),
        V("le filament", "филамент, пластиковая нить", "Ce filament est fait à partir de maïs.", "Этот филамент сделан из кукурузы."),
        V("une pièce", "деталь", "La pièce est sortie de l’imprimante avec un défaut.", "Деталь вышла из принтера с дефектом."),
        V("un support", "поддержка (при печати)", "Il faut enlever les supports après l’impression.", "После печати нужно снять поддержки.", form="supports"),
        V("l’impression", "печать", "L’impression a duré six heures.", "Печать длилась шесть часов.", g="f"),
        V("la découpe laser", "лазерная резка", "La découpe laser est très précise.", "Лазерная резка очень точная."),
        V("une fraiseuse", "фрезерный станок", "On utilise une fraiseuse pour usiner le bois.", "Для обработки дерева используют фрезерный станок."),
    ])],
    {"title": "Du crayon à l’imprimante 3D",
     "who": "Интервью студентки школы дизайна. Написано для урока.",
     "pre": C("« Du crayon à l’imprimante 3D ». О чём интервью?", ["как студентка проходит путь от скетча до печати", "как купить 3D-принтер", "история карандаша", "о выставке рисунков"]),
     "text": "« Je commence toujours à main levée, dans mon carnet de croquis. Le crayon est plus rapide que l’ordinateur pour chercher une idée. Quand une forme me "
             "plaît, je fais un dessin en perspective, puis je passe à la CAO. Je modélise l’objet dans un logiciel gratuit et je prépare un dessin technique avec "
             "une vue de face, une vue de dessus et une coupe. Ensuite, j’envoie le fichier au fablab. Pour les petites pièces, j’utilise l’imprimante 3D : une "
             "impression peut durer dix heures ! Pour les grandes pièces en bois, on préfère la découpe laser ou la fraiseuse. À la fin, je fais un rendu pour "
             "présenter le projet au jury. Mais pour moi, le plus important reste le premier croquis. »",
     "ru": "«Я всегда начинаю от руки, в скетчбуке. Карандаш быстрее компьютера, когда ищешь идею. Когда мне нравится форма, я делаю рисунок в перспективе, потом "
           "перехожу в САПР. Я моделирую предмет в бесплатной программе и готовлю технический чертёж с видом спереди, видом сверху и разрезом. Затем отправляю файл "
           "в фаблаб. Для маленьких деталей я использую 3D-принтер: печать может длиться десять часов! Для больших деревянных деталей лучше лазерная резка или "
           "фрезерный станок. В конце я делаю рендер, чтобы представить проект жюри. Но для меня самым важным остаётся первый скетч».",
     "quiz": [
         Q("Par quoi commence-t-elle toujours ?", ["par un croquis à main levée", "par la CAO", "par un rendu", "par une maquette"]),
         Q("Où envoie-t-elle le fichier ?", ["au fablab", "au jury", "au client", "à l’usine"]),
         Q("Que préfère-t-on pour les grandes pièces en bois ?", ["la découpe laser ou la fraiseuse", "l’imprimante 3D", "le dessin à main levée", "le rendu"]),
         VF("Pour elle, l’ordinateur est plus rapide pour trouver une idée.", 1),
         VF("Une impression peut durer dix heures.", 0),
         VF("Elle a gagné un prix avec ce projet.", 2),
     ],
     "hunt": ["main", "carnet", "crayon", "perspective", "cao", "modélise", "logiciel", "technique", "vue", "coupe", "fichier", "pièces", "imprimante", "impression",
              "découpe", "fraiseuse", "rendu"],
     "chunks": [["passer à", "переходить к"], ["quand une forme me plaît", "когда мне нравится форма"], ["un fablab", "фаблаб, открытая мастерская"],
                ["présenter un projet au jury", "представить проект жюри"], ["le plus important reste", "самым важным остаётся"], ["peut durer", "может длиться"]]},
    "рисунок, чертёж и печать",
    prev=W92, pool=W92,
    extra=[
        T("Я моделирую деталь в программе.", "Je modélise la pièce dans un logiciel.", "Je modélise la pièce avec un logiciel."),
        T("Печать длилась шесть часов.", "L’impression a duré six heures."),
        Qt("TCF · Sur le dessin technique, chaque dimension est indiquée par une ___ .", ["cote", "coupe", "vue", "perspective"],
           "На техническом чертеже каждый размер обозначен отдельной отметкой."),
        Dt("Envoie-moi le fichier pour l’imprimante 3D.", "Пришли мне файл для 3D-принтера."),
        Ot("Собери: «Я всегда начинаю с рисунка от руки»", ["Je commence", "toujours", "par un dessin", "à main levée"], "Je commence toujours par un dessin à main levée.",
           "Я всегда начинаю с рисунка от руки."),
    ],
    pieces=[P(3, "Прототип: две фразы — как ты его сделала (CAO, 3D-печать, макет из картона…).",
              "J'ai modélisé la lampe en CAO, puis j'ai imprimé le premier prototype en 3D. Il a fallu huit heures d'impression",
              r"\b(modélisé|modélisée|imprimé|imprimée|découpé|découpée|fabriqué|fabriquée|construit|maquette|prototype|cao|3d)\b", "modélisé / imprimé / maquette / prototype", words=(10, 35))],
    grammar=[
        Qt("Quand le fichier ___ prêt, je l’enverrai.", ["sera", "soit", "serait", "est été"], "Когда файл будет готов, я его отправлю."),
        Qt("Je préfère le crayon ___ il est plus rapide.", ["car", "donc", "pour", "afin"], "Я предпочитаю карандаш, так как он быстрее."),
        Qt("C’est le logiciel ___ je me sers tous les jours.", ["dont", "que", "où", "lequel"], "Это программа, которой я пользуюсь каждый день."),
        Qt("L’impression ___ pendant que je dormais.", ["s’est terminée", "s’est terminé", "a terminée", "est terminé"], "Печать закончилась, пока я спала."),
    ],
    wtext={"intro": "Сегодня в каркас — как сделан прототип (кусок в упражнениях) и сколько было версий.",
           "micro": [P(3, "Микрозадание: сколько версий было — J’ai fait trois versions / Il a fallu quatre itérations…",
                       "Il a fallu quatre versions. La dernière était beaucoup plus légère",
                       r"\b(versions?|itérations?|prototypes?)\b", "versions / itérations / prototypes", words=(6, 30))]},
    wrap={"task": "Доделай недоделанное. Открой свою любимую программу (Blender, Fusion, Illustrator…) и назови вслух 5 действий по-французски.",
          "can": ["говорить о рисунке: à main levée, un carnet de croquis, une perspective, un rendu", "читать чертёж: une vue de face, une coupe, une cote",
                  "рассказать о 3D-печати: modéliser, un fichier, l’impression, le filament"]},
    tcf=tcf_series(8, 60, "Все три части: «Structure de la langue», «Compréhension écrite» и «Compréhension orale». Без словаря, с таймером. "
                          "Потом запиши результат, а слова, из-за которых ошиблась, добавь в журнал ниже."),
    listening=[fc("a-voix-nue/de-l-objet-a-l-architecture-question-d-echelle-8102895", "matali crasset : « De l’objet à l’architecture, question d’échelle »",
                  "À voix nue", "29 мин",
                  "От предмета к архитектуре. 1. Запиши, какие масштабы проектов она называет (objet, meuble, maison…). 2. Выпиши 3 слова о рисунке или "
                  "проектировании. 3. По желанию: скажи вслух, чем, по её словам, отличается работа над предметом и над зданием.")],
    links=[["Ikonet: письменные принадлежности", IK + "communications-et-bureautique/communications/instruments-ecriture.php"],
           ["Ikonet: графические искусства", IK + "arts-et-architecture/arts-graphiques/"]])
DAYS.append(D93)

# ================================================================ 14.01 · урок 9.4 · производство
D94, W94 = lesson(
    "2027-01-14", 9, "9.4", "full", "Производство",
    [("Производство", [
        V("la fabrication", "изготовление", "La fabrication se fait en Italie.", "Изготовление происходит в Италии."),
        V("fabriquer", "изготавливать", "Cette entreprise fabrique des chaises depuis 1920.", "Эта компания делает стулья с 1920 года.", form="fabrique"),
        V("la production", "производство", "La production a commencé en mars.", "Производство началось в марте."),
        V("produire", "производить", "L’usine produit mille lampes par jour.", "Завод производит тысячу ламп в день.", form="produit"),
        V("en série", "серийно", "Cet objet est produit en série.", "Этот предмет производится серийно."),
        V("une petite série", "малая серия", "Nous fabriquons d’abord une petite série de cent pièces.", "Сначала мы делаем малую серию из ста штук."),
        V("une pièce unique", "уникальный экземпляр", "Ce vase est une pièce unique.", "Эта ваза — единственный экземпляр."),
        V("une usine", "завод", "L’usine se trouve près de Lyon.", "Завод находится под Лионом."),
        V("l’industrie", "промышленность", "L’industrie du meuble a beaucoup changé.", "Мебельная промышленность сильно изменилась.", g="f"),
        V("industriel / industrielle", "промышленный", "Le design industriel est né au XIXe siècle.", "Промышленный дизайн родился в XIX веке.", form="industriel"),
    ]), ("Ремесло", [
        V("un artisan", "ремесленник, мастер", "Un artisan a cousu chaque sac.", "Каждую сумку сшил мастер."),
        V("l’artisanat", "ремесло", "L’artisanat local attire les touristes.", "Местное ремесло привлекает туристов.", g="m"),
        V("le savoir-faire", "мастерство, ноу-хау", "Ce verrier a un savoir-faire unique.", "У этого стеклодува уникальное мастерство."),
        V("à la main", "вручную", "Chaque tasse est peinte à la main.", "Каждая чашка расписана вручную."),
    ]), ("Технологии", [
        V("un moule", "форма (для литья)", "Le moule coûte très cher.", "Форма стоит очень дорого."),
        V("le moulage", "литьё, формовка", "Le moulage permet de produire des formes complexes.", "Литьё позволяет делать сложные формы."),
        V("l’injection plastique", "литьё пластика под давлением", "L’injection plastique est rentable pour les grandes séries.", "Литьё пластика выгодно для больших серий.", g="f"),
        V("le thermoformage", "термоформовка", "Le thermoformage sert à fabriquer des emballages.", "Термоформовка служит для изготовления упаковки."),
        V("souder", "сваривать, паять", "On soude les tubes d’acier.", "Стальные трубы сваривают.", form="soude"),
        V("plier", "сгибать", "La feuille de métal est pliée en trois.", "Металлический лист сгибают втрое.", form="pliée"),
        V("la tôle", "листовой металл", "La tôle d’aluminium est découpée au laser.", "Алюминиевый лист режут лазером."),
        V("l’assemblage", "сборка", "L’assemblage final se fait à la main.", "Финальная сборка делается вручную.", g="m"),
    ]), ("Экономика", [
        V("le coût", "стоимость, издержки", "Le coût de production est trop élevé.", "Себестоимость слишком высокая."),
        V("un fournisseur", "поставщик", "Notre fournisseur de bois est en Suède.", "Наш поставщик дерева в Швеции."),
        V("rentable", "рентабельный, выгодный", "Une petite série est rarement rentable.", "Малая серия редко бывает выгодной."),
    ])],
    {"title": "Visite d’usine : comment naît une chaise en série",
     "who": "Отчёт студентов о поездке на завод. Написан для урока.",
     "pre": C("« Visite d’usine : comment naît une chaise en série ». О чём текст?", ["о серийном и ручном производстве", "о продаже стульев", "об истории Лиона", "о ремонте мебели"]),
     "text": "Cette semaine, notre promotion a visité une usine de meubles près de Lyon. Ici, on fabrique en série une chaise conçue en 1960. Le dossier en plastique "
             "est produit par injection plastique : un moule en acier, qui coûte plus de 100 000 euros, sert à produire des milliers de pièces identiques. Les pieds "
             "sont en tôle pliée, puis soudée par des robots. L’assemblage, lui, se fait encore à la main. Le directeur nous a expliqué que le moule n’est rentable "
             "qu’à partir de dix mille chaises. Le lendemain, nous avons rencontré un artisan qui fabrique des tabourets en petite série. Son savoir-faire est "
             "différent : pas de moule, mais des outils simples et beaucoup de temps. Le coût d’une pièce est plus élevé, mais chaque tabouret est presque une pièce unique.",
     "ru": "На этой неделе наш курс побывал на мебельном заводе под Лионом. Здесь серийно выпускают стул, придуманный в 1960 году. Пластиковую спинку делают литьём под "
           "давлением: стальная форма стоимостью больше 100 000 евро позволяет выпускать тысячи одинаковых деталей. Ножки из листового металла, его сгибают, а потом "
           "сваривают роботы. А сборка до сих пор делается вручную. Директор объяснил нам, что форма окупается только начиная с десяти тысяч стульев. На следующий день "
           "мы познакомились с мастером, который делает табуреты малыми сериями. У него другое мастерство: никакой формы, только простые инструменты и много времени. "
           "Одна вещь стоит дороже, зато каждый табурет — почти уникальный экземпляр.",
     "quiz": [
         Q("Comment est fabriqué le dossier de la chaise ?", ["par injection plastique", "à la main", "par découpe laser", "en tôle pliée"]),
         Q("À partir de combien de chaises le moule est-il rentable ?", ["dix mille", "mille", "cent", "cent mille"]),
         Q("Quelle est la différence chez l’artisan ?", ["pas de moule, des outils simples et beaucoup de temps", "il utilise des robots", "il produit plus vite", "ses tabourets sont moins chers"]),
         VF("L’assemblage des chaises se fait par des robots.", 1),
         VF("Le moule coûte plus de 100 000 euros.", 0),
         VF("L’artisan vend ses tabourets à l’étranger.", 2),
     ],
     "hunt": ["usine", "fabrique", "série", "produit", "injection", "moule", "produire", "pièces", "tôle", "pliée", "soudée", "assemblage", "main", "rentable",
              "artisan", "savoir-faire", "coût", "unique"],
     "chunks": [["notre promotion", "наш курс (выпуск)"], ["des milliers de", "тысячи"], ["identique", "одинаковый"], ["à partir de", "начиная с"],
                ["le lendemain", "на следующий день"], ["presque", "почти"]]},
    "производство",
    prev=W93, pool=W93,
    extra=[
        T("Этот стул производят серийно.", "Cette chaise est produite en série.", "On produit cette chaise en série."),
        T("Каждую чашку расписывают вручную.", "Chaque tasse est peinte à la main."),
        Qt("TCF · Pour produire des milliers de pièces en plastique, on utilise un ___ .", ["moule", "établi", "croquis", "fournisseur"],
           "Чтобы производить тысячи пластиковых деталей, используют форму для литья."),
        Dt("L’assemblage se fait encore à la main.", "Сборка до сих пор делается вручную."),
        Ot("Собери: «Небольшая серия редко бывает выгодной»", ["Une petite série", "est", "rarement", "rentable"], "Une petite série est rarement rentable.",
           "Малая серия редко бывает выгодной."),
    ],
    pieces=[P(3, "Как его можно произвести: две фразы — серийно или вручную, какая технология.",
              "Pour l'instant, c'est une pièce unique. Mais on pourrait la produire en petite série par moulage",
              r"\b(en série|petite série|pièce unique|à la main|moulage|injection|thermoformage|artisan|usine|produire|fabriquer)\b", "en série / à la main / moulage…", words=(10, 35))],
    grammar=[
        Qt("Le directeur nous a dit que le moule ___ très cher.", ["coûtait", "coûtera eu", "coûtant", "ait coûté"], "Директор сказал нам, что форма стоила очень дорого."),
        Qt("Si on produisait plus de chaises, le moule ___ rentable.", ["serait", "sera", "était", "soit"], "Если бы производили больше стульев, форма окупилась бы."),
        Qt("Les pieds sont ___ par des robots.", ["soudés", "soudé", "souder", "soudant"], "Ножки сваривают роботы."),
        Qt("L’artisan ___ nous avons rencontré fabrique des tabourets.", ["que", "qui", "dont", "où"], "Мастер, с которым мы познакомились, делает табуреты."),
    ],
    wtext={"intro": "Сегодня в каркас — как предмет можно произвести (кусок в упражнениях) и что ты сделала бы дальше.",
           "micro": [P(5, "Микрозадание: что дальше — conditionnel: Je voudrais… / On pourrait… / Il faudrait…",
                       "Je voudrais trouver un fabricant. On pourrait aussi vendre l'objet en kit",
                       r"\b(je voudrais|j'aimerais|on pourrait|je pourrais|il faudrait)\b", "je voudrais / on pourrait / il faudrait", words=(8, 30))]},
    wrap={"task": "Доделай недоделанное. Возьми любой пластиковый предмет и найди на нём следы производства (шов от формы, точку литья). Опиши вслух, как его сделали.",
          "can": ["различать серийное и ручное производство: en série, une pièce unique, à la main", "назвать технологии: le moulage, l’injection plastique, souder, plier",
                  "говорить о цене производства: le coût, rentable, un fournisseur"]},
    tcf=tcf_series(9, 60, "Все три части: «Structure de la langue», «Compréhension écrite» и «Compréhension orale». Без словаря, с таймером. "
                          "Потом запиши результат, а слова, из-за которых ошиблась, добавь в журнал ниже."),
    listening=[ext("https://www.radio.fr/podcast/disegno2", "Disegno : « Design industriel et objet de série »", "Cité du design", "≈24 мин", "radio.fr",
                   "Подкаст Cité du design (Сент-Этьен). Найди в списке выпуск « Design industriel et objet de série » с Joris Thomas. 1. Запиши 3 этапа производства, "
                   "которые он называет. 2. Выпиши 3 слова урока, которые услышишь. 3. По желанию дослушай фоном.")],
    links=[["Ikonet: ремёсла", IK + "arts-et-architecture/artisanat/"],
           ["Ikonet: сталь", IK + "bricolage-et-jardinage/bricolage/materiaux-de-base/acier.php"]])
DAYS.append(D94)

# ================================================================ 15.01 · урок 9.5 · экодизайн
D95, W95 = lesson(
    "2027-01-15", 9, "9.5", "full", "Экодизайн и долгая жизнь вещей",
    [("Жизненный цикл", [
        V("l’écoconception", "экопроектирование", "L’écoconception réduit l’impact des objets sur l’environnement.", "Экопроектирование уменьшает воздействие вещей на природу.", g="f"),
        V("le cycle de vie", "жизненный цикл", "On étudie tout le cycle de vie du produit.", "Изучают весь жизненный цикл продукта."),
        V("l’impact", "воздействие", "Le transport a un impact important.", "Транспорт оказывает сильное воздействие.", g="m"),
        V("l’empreinte carbone", "углеродный след", "L’empreinte carbone de ce jean est énorme.", "Углеродный след этих джинсов огромен.", g="f"),
        V("une ressource", "ресурс", "L’eau est une ressource précieuse.", "Вода — ценный ресурс."),
        V("les matières premières", "сырьё", "Le prix des matières premières augmente.", "Цены на сырьё растут.", g="f"),
        V("les déchets", "отходы", "L’usine produit peu de déchets.", "Завод производит мало отходов.", g="m"),
        V("le gaspillage", "расточительство", "Le gaspillage de matériaux coûte cher.", "Расточительство материалов дорого обходится."),
    ]), ("Долгая жизнь вещей", [
        V("durable", "долговечный; устойчивый", "Un objet durable dure longtemps.", "Долговечный предмет служит долго."),
        V("la durabilité", "долговечность", "La durabilité est un argument de vente.", "Долговечность — аргумент для продажи."),
        V("réparer", "чинить", "Je fais réparer mon vélo au lieu d’en acheter un neuf.", "Я отдаю велосипед в ремонт, а не покупаю новый."),
        V("réparable", "ремонтопригодный", "Ce téléphone est facilement réparable.", "Этот телефон легко ремонтировать."),
        V("démontable", "разборный", "Le meuble est démontable : on peut changer chaque pièce.", "Мебель разборная: можно заменить каждую деталь."),
        V("remplacer", "заменять", "On peut remplacer la batterie soi-même.", "Батарею можно заменить самостоятельно."),
        V("l’obsolescence programmée", "запланированное устаревание", "L’obsolescence programmée est interdite en France.", "Запланированное устаревание запрещено во Франции.", g="f"),
        V("le réemploi", "повторное использование", "Le réemploi des bouteilles en verre revient.", "Повторное использование стеклянных бутылок возвращается."),
        V("la seconde main", "секонд-хенд, б/у", "J’achète mes meubles de seconde main.", "Я покупаю мебель б/у."),
        V("recycler", "перерабатывать", "On recycle l’aluminium des canettes.", "Алюминий банок перерабатывают.", form="recycle"),
    ]), ("Новые материалы", [
        V("un biomatériau", "биоматериал", "Ce biomatériau est fait à partir de déchets agricoles.", "Этот биоматериал сделан из сельскохозяйственных отходов."),
        V("le mycélium", "мицелий", "Le mycélium pousse dans un moule en quelques jours.", "Мицелий вырастает в форме за несколько дней."),
        V("biodégradable", "биоразлагаемый", "L’emballage est biodégradable.", "Упаковка биоразлагаемая."),
        V("biosourcé / biosourcée", "биологического происхождения", "Le plastique biosourcé vient de plantes.", "Биопластик получают из растений.", form="biosourcé"),
        V("local / locale", "местный", "Nous utilisons du bois local.", "Мы используем местное дерево.", form="local"),
        V("les circuits courts", "короткие цепочки поставок", "Les circuits courts réduisent le transport.", "Короткие цепочки поставок сокращают перевозки.", g="m"),
    ])],
    {"title": "Une lampe qui pousse",
     "who": "Статья о молодой компании. Написана для урока.",
     "pre": C("« Une lampe qui pousse ». О чём статья?", ["о лампе из грибного мицелия", "о комнатных растениях", "о сельском хозяйстве", "о новом виде света"]),
     "text": "Et si on faisait pousser nos objets au lieu de les fabriquer ? Une jeune entreprise bretonne produit des abat-jour en mycélium, la partie souterraine "
             "des champignons. On mélange le mycélium avec des déchets agricoles, puis on met le tout dans un moule : en une semaine, la matière pousse et prend la "
             "forme voulue. Ce biomatériau est léger, solide et biodégradable. « Notre objectif, c’est l’écoconception : réduire l’impact sur tout le cycle de vie », "
             "explique la fondatrice. Les matières premières sont locales, et la lampe est démontable : on peut remplacer l’abat-jour sans jeter le reste. C’est le "
             "contraire de l’obsolescence programmée. Seule limite : le prix. Une lampe coûte 180 euros, ce qui reste cher pour un objet du quotidien.",
     "ru": "А что, если выращивать наши вещи, а не производить их? Молодая бретонская компания делает абажуры из мицелия — подземной части грибов. Мицелий смешивают "
           "с сельскохозяйственными отходами, потом всё вместе кладут в форму: за неделю материал вырастает и принимает нужную форму. Этот биоматериал лёгкий, прочный "
           "и биоразлагаемый. «Наша цель — экопроектирование: уменьшить воздействие на протяжении всего жизненного цикла», — объясняет основательница. Сырьё местное, "
           "а лампа разборная: абажур можно заменить, не выбрасывая остальное. Это противоположность запланированному устареванию. Единственное ограничение — цена. "
           "Лампа стоит 180 евро, а это всё же дорого для повседневной вещи.",
     "quiz": [
         Q("Qu’est-ce que le mycélium ?", ["la partie souterraine des champignons", "un plastique recyclé", "un bois rare", "une sorte de verre"]),
         Q("Combien de temps faut-il pour que la matière pousse ?", ["une semaine", "un jour", "un mois", "un an"]),
         Q("Quelle est la seule limite de la lampe ?", ["son prix", "son poids", "sa fragilité", "sa couleur"]),
         VF("On peut remplacer l’abat-jour sans jeter la lampe.", 0),
         VF("Les matières premières viennent d’Asie.", 1),
         VF("L’entreprise vend aussi des chaises.", 2),
     ],
     "hunt": ["mycélium", "déchets", "biomatériau", "biodégradable", "écoconception", "impact", "cycle", "matières", "locales", "démontable", "remplacer", "obsolescence"],
     "chunks": [["faire pousser", "выращивать"], ["au lieu de", "вместо того чтобы"], ["le tout", "всё вместе"], ["prendre la forme voulue", "принимать нужную форму"],
                ["sans jeter le reste", "не выбрасывая остальное"], ["le contraire de", "противоположность"]]},
    "экодизайн",
    prev=W94, pool=W94,
    extra=[
        T("Этот шкаф разборный и ремонтопригодный.", "Cette armoire est démontable et réparable."),
        T("Я покупаю мебель б/у.", "J’achète mes meubles de seconde main.", "J’achète des meubles de seconde main."),
        Qt("TCF · Un objet conçu pour tomber en panne rapidement est un exemple d’___ .", ["obsolescence programmée", "écoconception", "artisanat", "emballage"],
           "Предмет, задуманный, чтобы быстро сломаться, — пример запланированного устаревания."),
        Dt("On mélange le mycélium avec des déchets agricoles.", "Мицелий смешивают с сельскохозяйственными отходами."),
        Ot("Собери: «Короткие цепочки сокращают перевозки»", ["Les circuits courts", "réduisent", "le", "transport"], "Les circuits courts réduisent le transport.",
           "Короткие цепочки поставок сокращают перевозки."),
    ],
    pieces=[P(5, "Результат: две фразы — что получилось и чем предмет экологичен (durable, réparable, local…).",
              "Le résultat est une lampe démontable en bois local. On peut remplacer chaque pièce, donc elle est durable",
              r"\b(durable|réparable|démontable|recyclable|biodégradable|local|locale|seconde main|réemploi|recyclé|recyclée|biosourcé|biosourcée)s?\b",
              "durable / réparable / démontable / local", words=(10, 35))],
    grammar=[
        Qt("Et si on ___ pousser nos objets ?", ["faisait", "fait", "fera", "ferait"], "А что, если выращивать наши вещи?"),
        Qt("Bien que la lampe ___ chère, elle se vend bien.", ["soit", "est", "sera", "était"], "Хотя лампа дорогая, она хорошо продаётся."),
        Qt("On peut changer l’abat-jour ___ jeter la lampe.", ["sans", "sans que", "pour que", "malgré"], "Абажур можно заменить, не выбрасывая лампу."),
        Qt("Je préfère réparer mon vélo ___ acheter un neuf.", ["plutôt que d’", "pour qu’", "à cause d’", "parce qu’"], "Я предпочитаю чинить велосипед, а не покупать новый."),
    ],
    wtext={"intro": "Сегодня в каркас — результат (кусок в упражнениях) и что ты изменила после тестов. Завтра финал.",
           "micro": [P(4, "Микрозадание: что ты изменила после тестов — Après les tests, j’ai changé… parce que…",
                       "Après les tests, j'ai changé la poignée parce qu'elle était trop fine",
                       r"\b(après les tests|j'ai changé|j'ai modifié|j'ai amélioré|j'ai remplacé)\b", "après les tests, j’ai changé…", words=(8, 30))]},
    wrap={"task": "Доделай недоделанное. Завтра финал: перечитай куски и проверь, что в каждой части есть слова юнита.",
          "can": ["говорить о жизненном цикле: l’écoconception, l’empreinte carbone, les déchets", "сказать, что вещь живёт долго: durable, réparable, démontable, la seconde main",
                  "назвать новые материалы: un biomatériau, le mycélium, biosourcé"]},
    tcf=tcf_series(10, 60, "Все три части: «Structure de la langue», «Compréhension écrite» и «Compréhension orale». Без словаря, с таймером. "
                           "Потом запиши результат, а слова, из-за которых ошиблась, добавь в журнал ниже. Это последняя серия перед неделями симуляций."),
    listening=[ext("https://podcasts.apple.com/fr/podcast/podcast/id1878626604", "Établi : выпуск с Tony Jouanneau (textile et vivant)", "ENSCI – Les Ateliers",
                   "≈22 мин", "Apple Podcasts",
                   "Подкаст парижской школы промышленного дизайна ENSCI. Найди выпуск с Tony Jouanneau о текстиле и живом. 1. Запиши, с какими материалами он работает. "
                   "2. Выпиши 3 слова урока (vivant, matière, durable…). 3. По желанию дослушай фоном. Есть и на Spotify.")],
    links=[["Википедия: Écoconception", WIKI + "%C3%89coconception"],
           ["Ikonet: энергия", IK + "energies/"]])
DAYS.append(D95)

# ================================================================ 16.01 · урок 9.6 · финал юнита
DAYS.append(final_day(
    "2027-01-16", 9, "9.6", "Финал юнита: пост о своём проекте", "120–150",
    {"title": "Чтение: Design industriel", "book": "Википедия", "part": "статья « Design industriel »: вступление и определение",
     "url": WIKI + "Design_industriel", "label": "Открыть статью",
     "task": "Статья о том, что такое промышленный дизайн, — почти вся лексика юнита. Прочитай вступление и первый раздел. Подчеркни мысленно слова, "
             "которые учила на этой неделе, потом ответь на вопросы.",
     "gloss": [["la conception", "проектирование"], ["un produit", "продукт, изделие"], ["les fonctionnalités", "функции"], ["prendre en compte", "учитывать"],
               ["la production de masse", "массовое производство"], ["s’inspirer de", "вдохновляться"], ["s’opposer à", "противопоставляться"],
               ["un designer produit", "продуктовый дизайнер"], ["l’esthétique", "эстетика"], ["un procédé", "способ, технология"]],
     "quiz": [
         C("Selon l’article, qu’est-ce que le design industriel ?", ["la conception d’un produit", "la décoration des usines", "la vente d’objets d’art", "la réparation des machines"]),
         C("Quelles contraintes le designer doit-il prendre en compte ?", ["les matériaux, les fonctionnalités, l’ergonomie", "seulement la couleur", "seulement le prix de vente", "le goût du directeur"]),
         C("Quel document décrit les besoins du projet ?", ["le cahier des charges", "le catalogue", "le mode d’emploi", "la facture"]),
         C("Quel designer de Braun a inspiré Apple ?", ["Dieter Rams", "Walter Gropius", "Philippe Starck", "Le Corbusier"]),
         C("À quoi l’article oppose-t-il le design industriel ?", ["à l’artisanat et à l’art", "à l’architecture", "au graphisme", "à l’ingénierie"]),
     ]},
    film("Abstract : l’art du design — Neri Oxman",
         "Сезон 2, серия про Neri Oxman (дизайн, биоматериалы, 3D-печать). Лови слова юнита: matériau, prototype, imprimer, vivant, fabrication — выпиши 5 фраз в поле ниже."),
    {"intro": "Сайт собрал твои куски за неделю в черновик. Доведи пост до 120–150 слов: потребность, исследование, прототип, тесты, результат. "
              "Потом скопируй запрос для Claude, исправь 3 места, которые он отметит, и прочитай текст вслух.",
     "checklist": ["потребность: Au départ, il y avait un problème…", "исследование: j’ai observé…, j’ai fait des croquis", "прототип: maquette / CAO / impression 3D",
                   "тесты в imparfait: la poignée était trop…", "что изменила: après les tests, j’ai changé…", "результат: durable, réparable, local…",
                   "что дальше: je voudrais… / on pourrait…", "связки: d’abord, ensuite, après, enfin", "от 120 до 150 слов"]},
    {"task": "Итог юнита. Отметь, что получается. Со следующей недели — каждый день симуляция TCF.",
     "unit": True, "can": ["рассказать о своём проекте за 2 минуты: от брифа до прототипа"]}))
DAYS.append(sunday("2027-01-17"))
WORDS = W95
