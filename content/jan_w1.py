# -*- coding: utf-8 -*-
"""Январь, неделя 1: юнит 8 « Objets du quotidien » (02–09.01).

Разгрузочная неделя (по плану «Месяц 4»): 04–08.01 по 150 минут, серии TCF 1–5. Главное — лексика предметного
дизайна: формы, материалы, мастерская, цвет и фактура, размеры, мебель и части предметов. Тексты уроков написаны
для уроков. Идентификаторы — ключи прогресса: только дописывать в конец.
"""
from jan_common import (V, P, Q, VF, C, T, Qt, Ot, Dt, IK, FC, WIKI, lesson, final_day, tcf_series, fc, film, sunday)  # noqa: F401

UNIT = {
    "id": 8, "name": "Objets du quotidien",
    "situation": "Предметы вокруг: описать вещь как дизайнер — форма, материалы, фактура, размеры, из каких частей она состоит и как ею пользуются.",
    "can": [
        "описать форму предмета: rond, cylindrique, arrondi, une courbe",
        "назвать 20 материалов и сказать, из чего сделана вещь: en bois, en acier",
        "назвать инструменты мастерской и рассказать, как собран предмет",
        "описать цвет, фактуру и отделку: mat, lisse, foncé, le vernis",
        "назвать размеры и вес: elle fait 40 cm de haut",
        "написать пост о предмете на 120–150 слов — письменное задание 2 формата TCF",
    ],
    "task": "Sur un forum de design, on vous demande de présenter un objet du quotidien que vous aimez : décrivez sa forme, ses matériaux "
            "et son usage, et expliquez pourquoi vous l’appréciez. (120–150 mots)",
    "min": 120, "max": 150, "tcf": 2, "level": "B1, цель — B2",
    "grammar": "лексика предметов (формы, материалы en + существительное, размеры), относительные qui / que / dont, ce que / ce qui, сравнение plus … que, пассив est fabriqué / sont assemblés",
    "parts": [
        {"n": 1, "fr": "L’objet", "ru": "что за предмет и откуда он у тебя"},
        {"n": 2, "fr": "La forme", "ru": "форма, линии, цвет, размеры"},
        {"n": 3, "fr": "Les matériaux", "ru": "из чего сделан и как собран"},
        {"n": 4, "fr": "L’usage", "ru": "для чего, когда и где им пользуешься"},
        {"n": 5, "fr": "Mon avis", "ru": "что нравится и почему советуешь"},
    ],
}

WEEK = ("Разгрузочная неделя: 150 минут. Если ты в поездке, минимум на день — карточки и лексика (40 минут); "
        "остальное можно сделать позже — урок подождёт в очереди.")

DAYS = [sunday("2027-01-01")]

# ================================================================ 02.01 · урок 8.1 · формы
D81, W81 = lesson(
    "2027-01-02", 8, "8.1", "start", "Формы и объёмы",
    [("Геометрические формы", [
        V("une forme", "форма", "Cette lampe a une forme très simple.", "У этой лампы очень простая форма."),
        V("rond / ronde", "круглый", "J’ai acheté une table ronde pour la cuisine.", "Я купила круглый стол для кухни.", form="ronde"),
        V("carré / carrée", "квадратный", "Le tabouret a une assise carrée.", "У табурета квадратное сиденье.", form="carrée"),
        V("rectangulaire", "прямоугольный", "Le bureau est rectangulaire et très long.", "Письменный стол прямоугольный и очень длинный."),
        V("ovale", "овальный", "Le miroir ovale est au-dessus du lavabo.", "Овальное зеркало висит над раковиной."),
        V("triangulaire", "треугольный", "Ce porte-clés est triangulaire.", "Этот брелок треугольный."),
        V("un cercle", "круг, окружность", "Dessine un cercle au centre de la feuille.", "Нарисуй круг в центре листа."),
        V("un carré", "квадрат", "Le logo est un carré noir.", "Логотип — чёрный квадрат."),
    ]), ("Объёмные тела", [
        V("un cube", "куб", "Ce haut-parleur ressemble à un petit cube.", "Эта колонка похожа на маленький куб."),
        V("une sphère", "шар, сфера", "La lampe est une sphère en verre blanc.", "Лампа — шар из белого стекла."),
        V("un cylindre", "цилиндр", "Le vase est un simple cylindre.", "Ваза — простой цилиндр."),
        V("un cône", "конус", "L’abat-jour a la forme d’un cône.", "Абажур имеет форму конуса."),
        V("cylindrique", "цилиндрический", "Le stylo est cylindrique.", "Ручка цилиндрическая."),
        V("le volume", "объём", "Avec ce volume, la boîte peut contenir dix livres.", "При таком объёме в коробку поместится десять книг."),
    ]), ("Линии и края", [
        V("une ligne", "линия", "J’aime les lignes droites de ce meuble.", "Мне нравятся прямые линии этой мебели.", form="lignes"),
        V("une courbe", "изгиб, кривая", "La courbe du dossier suit la forme du dos.", "Изгиб спинки повторяет форму спины."),
        V("droit / droite", "прямой", "Trace une ligne droite avec la règle.", "Проведи прямую линию по линейке.", form="droite"),
        V("un angle", "угол", "Cet angle de la table est dangereux pour les enfants.", "Этот угол стола опасен для детей."),
        V("un bord", "край", "Le bord du verre est très fin.", "Край стакана очень тонкий."),
        V("arrondi / arrondie", "скруглённый", "Les angles sont arrondis pour éviter les accidents.", "Углы скруглены, чтобы избежать травм.", form="arrondis"),
        V("pointu / pointue", "острый, заострённый", "Ce crayon est trop pointu.", "Этот карандаш слишком острый.", form="pointu"),
        V("plat / plate", "плоский", "Il me faut une boîte plate pour ranger mes dessins.", "Мне нужна плоская коробка для рисунков.", form="plate"),
        V("creux / creuse", "полый, пустой внутри", "Le pied de la lampe est creux : le fil passe à l’intérieur.", "Ножка лампы полая: провод проходит внутри.", form="creux"),
        V("l’intérieur", "внутренняя часть", "L’intérieur de la boîte est bleu.", "Внутри коробка синяя.", g="m"),
    ])],
    {"title": "Mon objet préféré : une lampe de bureau",
     "who": "Пост на форуме о дизайне. Написан для урока: почти в каждой фразе — слово о форме.",
     "pre": C("Пост на форуме: « Mon objet préféré ». Что будет в тексте?", ["описание предмета", "инструкция по сборке", "реклама магазина", "новость о выставке"]),
     "text": "Bonjour à tous ! Je vous présente ma lampe de bureau préférée. Sa forme est très simple : la base est un cylindre plat, le pied est un tube creux "
             "et l’abat-jour est une moitié de sphère. Il n’y a pas d’angle pointu : tous les bords sont arrondis, donc on peut la poser sans danger sur une table "
             "d’enfant. Ce que j’aime, ce sont les lignes : une ligne droite pour le pied, une courbe douce pour la tête. Vue de dessus, la lampe est un cercle parfait. "
             "Elle n’occupe pas beaucoup de volume sur mon bureau rectangulaire. Bref, c’est un objet qui a l’air facile à dessiner… mais je sais maintenant que la "
             "simplicité demande beaucoup de travail !",
     "ru": "Всем привет! Представляю вам мою любимую настольную лампу. Её форма очень простая: основание — плоский цилиндр, ножка — полая трубка, а абажур — половина "
           "сферы. Острых углов нет: все края скруглены, поэтому её можно спокойно поставить на детский стол. Что мне нравится, так это линии: прямая линия ножки и мягкий "
           "изгиб головы. Сверху лампа — идеальный круг. Она занимает немного места на моём прямоугольном столе. Короче говоря, этот предмет кажется простым для рисования… "
           "но теперь я знаю, что простота требует много труда!",
     "quiz": [
         Q("De quel objet parle l’auteur ?", ["d’une lampe de bureau", "d’une table d’enfant", "d’un bureau", "d’un abat-jour en tissu"]),
         Q("Pourquoi peut-on poser la lampe sur une table d’enfant ?", ["les bords sont arrondis", "elle est très légère", "elle est en plastique", "elle ne chauffe pas"]),
         Q("Quelle forme a la lampe vue de dessus ?", ["un cercle", "un carré", "un triangle", "un rectangle"]),
         VF("Le pied de la lampe est creux.", 0),
         VF("La lampe prend beaucoup de place sur le bureau.", 1),
         VF("L’auteur a dessiné cette lampe.", 2),
     ],
     "hunt": ["forme", "cylindre", "plat", "creux", "sphère", "angle", "pointu", "bords", "arrondis", "lignes", "ligne", "droite", "courbe", "cercle", "volume", "rectangulaire"],
     "chunks": [["vu de dessus", "вид сверху"], ["sans danger", "безопасно"], ["avoir l’air", "выглядеть, казаться"], ["occuper de la place", "занимать место"],
                ["bref", "короче говоря"], ["demander du travail", "требовать труда"]]},
    "форма, линии и края",
    extra=[
        T("Ваза имеет форму цилиндра.", "Le vase a la forme d’un cylindre.", "Le vase a une forme cylindrique.", "Le vase est cylindrique."),
        T("Все углы скруглены.", "Tous les angles sont arrondis."),
        Qt("TCF · Cette table n’a pas d’angles : elle est ___ .", ["ronde", "carrée", "pointue", "rectangulaire"], "У этого стола нет углов: он круглый."),
        Dt("Le pied de la lampe est un tube creux.", "Ножка лампы — полая трубка."),
        Ot("Собери: «Абажур имеет форму конуса»", ["L’abat-jour", "a", "la forme", "d’un cône"], "L’abat-jour a la forme d’un cône.", "Абажур имеет форму конуса."),
    ],
    pieces=[P(2, "Форма твоего предмета: две фразы — какая форма, какие линии и края.", "Ma lampe a une forme simple : la base est ronde. Tous les bords sont arrondis",
              r"\b(rond|ronde|carré|carrée|rectangulaire|ovale|triangulaire|cylindrique|sphérique|conique|arrondi|arrondie|courbe|plat|plate|creux|creuse|droit|droite)s?\b",
              "слово формы: rond, carré, arrondi…", words=(10, 35))],
    wtext={"intro": "Новый юнит — новый текст: на форуме о дизайне ты представляешь предмет на каждый день, который тебе нравится (лампа, чашка, рюкзак, стул…). "
                    "Задание 2 TCF, 120–150 слов. В январе каждый кусок — две фразы, и в каждом должны быть слова урока.",
           "micro": [P(1, "Микрозадание: какой предмет и откуда он у тебя. Начни с « L’objet que je voudrais vous présenter, c’est… »",
                       "L'objet que je voudrais vous présenter, c'est ma lampe de bureau. Je l'utilise tous les jours depuis trois ans",
                       r"\b(c'est|il s'agit d)", "c’est… / il s’agit de…", words=(10, 35))]},
    wrap={"task": "Доделай недоделанное. Потом опиши вслух 3 предмета вокруг себя: форма, линии, края.",
          "can": ["назвать форму предмета: rond, carré, cylindrique, conique", "описать линии и края: une courbe, arrondi, pointu", "начать пост о предмете: L’objet que je voudrais vous présenter…"]},
    listening=[fc("a-voix-nue/le-monde-des-objets-8870738", "matali crasset : « Le monde des objets »", "À voix nue", "29 мин",
                  "Дизайнер matali crasset рассказывает о своих предметах. 1. Первые 15 минут слушай без текста: какие предметы она называет? Запиши 5. "
                  "2. Выпиши 3 слова о форме или функции (forme, usage, objet…). 3. По желанию дослушай фоном.")],
    links=[["Ikonet: геометрические формы", IK + "science/symboles-scientifiques-usuels/geometrie.php"],
           ["Ikonet: светильники", IK + "maison/ameublement-de-la-maison/luminaires.php"]],
    intro="Январь — режим TCF и лексика. Новой грамматики нет: в каждом уроке 20–25 слов предметного дизайна по подтемам, текст с этими словами "
          "и упражнения на них. Грамматика ноября и декабря повторяется спиралью в спринте.",
    start=True)
DAYS += [D81, sunday("2027-01-03")]

# ================================================================ 04.01 · урок 8.2 · материалы
D82, W82 = lesson(
    "2027-01-04", 8, "8.2", "light", "Материалы",
    [("Дерево и натуральные материалы", [
        V("le bois", "дерево (материал)", "Cette chaise est en bois massif.", "Этот стул из массива дерева."),
        V("le chêne", "дуб", "La table est en chêne clair.", "Стол из светлого дуба."),
        V("le contreplaqué", "фанера", "On a découpé la maquette dans du contreplaqué.", "Макет вырезали из фанеры."),
        V("le liège", "пробка", "Le couvercle du pot est en liège.", "Крышка банки из пробки."),
        V("le rotin", "ротанг", "Ma grand-mère avait un fauteuil en rotin.", "У моей бабушки было кресло из ротанга."),
        V("le cuir", "кожа (материал)", "Le sac est en cuir naturel.", "Сумка из натуральной кожи."),
        V("le tissu", "ткань", "Le tissu du canapé est facile à laver.", "Ткань дивана легко стирать."),
    ]), ("Металлы", [
        V("le métal", "металл", "Le pied de la lampe est en métal.", "Ножка лампы из металла."),
        V("l’acier", "сталь", "Les couverts sont en acier inoxydable.", "Столовые приборы из нержавеющей стали.", g="m"),
        V("l’aluminium", "алюминий", "L’aluminium est léger et ne rouille pas.", "Алюминий лёгкий и не ржавеет.", g="m"),
        V("le laiton", "латунь", "Les poignées en laiton donnent un air chic au meuble.", "Латунные ручки придают мебели шикарный вид."),
        V("le cuivre", "медь", "Cette casserole en cuivre chauffe très vite.", "Эта медная кастрюля очень быстро нагревается."),
        V("rouiller", "ржаветь", "Le fer rouille sous la pluie.", "Железо ржавеет под дождём.", form="rouille"),
    ]), ("Керамика, стекло, пластик", [
        V("le verre", "стекло", "La carafe est en verre soufflé.", "Графин из выдувного стекла."),
        V("la céramique", "керамика", "Elle fabrique des tasses en céramique.", "Она делает керамические чашки."),
        V("la porcelaine", "фарфор", "Ces assiettes en porcelaine sont très fines.", "Эти фарфоровые тарелки очень тонкие."),
        V("le grès", "каменная керамика (грес)", "Le grès est plus solide que la terre cuite.", "Каменная керамика прочнее терракоты."),
        V("le plastique", "пластик", "Ce jouet est en plastique recyclé.", "Эта игрушка из переработанного пластика."),
        V("le caoutchouc", "резина", "Les pieds en caoutchouc protègent le sol.", "Резиновые ножки защищают пол."),
        V("le béton", "бетон", "Le lavabo est en béton ciré.", "Раковина из полированного бетона."),
    ]), ("Свойства материалов", [
        V("solide", "прочный", "Ce matériau est léger mais très solide.", "Этот материал лёгкий, но очень прочный."),
        V("léger / légère", "лёгкий", "Le vélo est très léger : il pèse huit kilos.", "Велосипед очень лёгкий: весит восемь килограммов.", form="léger"),
        V("lourd / lourde", "тяжёлый", "Le marbre est beau mais très lourd.", "Мрамор красивый, но очень тяжёлый.", form="lourd"),
        V("fragile", "хрупкий", "Attention, la porcelaine est fragile.", "Осторожно, фарфор хрупкий."),
        V("recyclable", "перерабатываемый", "L’aluminium est recyclable à l’infini.", "Алюминий можно перерабатывать бесконечно."),
    ])],
    {"title": "Ce que disent les objets de ma cuisine",
     "who": "Пост из блога студентки-дизайнера. Написан для урока: в нём 12 материалов.",
     "pre": C("Блог: « Ce que disent les objets de ma cuisine ». О чём текст?", ["из чего сделаны вещи на кухне", "рецепты блюд", "как убрать кухню", "где купить посуду"]),
     "text": "Ce matin, j’ai regardé ma cuisine avec les yeux d’une designer. La table est en chêne, solide et un peu lourde. Les chaises sont en métal, mais l’assise "
             "est en rotin. Sur l’étagère, il y a des tasses en céramique et deux assiettes en porcelaine, très fragiles. Ma bouilloire est en acier ; la vieille "
             "casserole de ma mère est en cuivre. Les boîtes pour le thé ont un couvercle en liège. Et le plastique ? Il est partout : les pieds en caoutchouc des "
             "chaises, les poignées des placards, les sacs… Le verre et l’aluminium sont recyclables, mais beaucoup d’objets en plastique ne le sont pas. "
             "Ma conclusion : choisir un matériau, c’est choisir la vie de l’objet.",
     "ru": "Сегодня утром я посмотрела на свою кухню глазами дизайнера. Стол из дуба, прочный и немного тяжёлый. Стулья металлические, но сиденье из ротанга. На полке — "
           "керамические чашки и две фарфоровые тарелки, очень хрупкие. Мой чайник стальной, а старая мамина кастрюля — медная. У коробок для чая пробковые крышки. "
           "А пластик? Он повсюду: резиновые ножки стульев, ручки шкафчиков, пакеты… Стекло и алюминий перерабатываются, а многие пластиковые вещи — нет. "
           "Мой вывод: выбрать материал — значит выбрать жизнь предмета.",
     "quiz": [
         Q("En quoi est la table ?", ["en chêne", "en métal", "en rotin", "en verre"]),
         Q("Qu’est-ce qui est en liège ?", ["les couvercles des boîtes à thé", "les assiettes", "les poignées des placards", "les pieds des chaises"]),
         Q("Selon l’auteure, que décide le choix d’un matériau ?", ["la vie de l’objet", "le prix de l’objet", "la couleur de la cuisine", "rien d’important"]),
         VF("Les chaises sont entièrement en rotin.", 1),
         VF("La casserole en cuivre était à sa mère.", 0),
         VF("L’auteure va arrêter d’acheter du plastique.", 2),
     ],
     "hunt": ["chêne", "métal", "rotin", "céramique", "porcelaine", "acier", "cuivre", "liège", "plastique", "caoutchouc", "verre", "aluminium"],
     "chunks": [["avec les yeux de", "глазами (кого-то)"], ["être partout", "быть повсюду"], ["un placard", "шкафчик"], ["ne pas l’être", "не быть таковым"],
                ["choisir, c’est…", "выбрать — значит…"], ["un peu lourd", "тяжеловатый"]]},
    "материалы",
    prev=W81,
    extra=[
        T("Стол из дуба, а ножки из стали.", "La table est en chêne et les pieds sont en acier.", "La table est en chêne, et les pieds sont en acier.",
          "La table est en chêne mais les pieds sont en acier."),
        T("Этот материал лёгкий, но прочный.", "Ce matériau est léger mais solide.", "Ce matériau est léger mais très solide."),
        Qt("TCF · Le verre se casse facilement : c’est un matériau ___ .", ["fragile", "solide", "lourd", "recyclé"], "Стекло легко бьётся: это хрупкий материал."),
        Dt("Les poignées sont en laiton et le plateau est en marbre.", "Ручки из латуни, а столешница из мрамора."),
        Ot("Собери: «Чашки из керамики, а тарелки из фарфора»", ["Les tasses", "sont en céramique", "et les assiettes", "en porcelaine"],
           "Les tasses sont en céramique et les assiettes en porcelaine.", "Чашки из керамики, а тарелки из фарфора."),
    ],
    pieces=[P(3, "Из чего сделан твой предмет: две фразы — материалы и их свойства.", "Elle est en métal et en verre. Le métal est léger mais très solide",
              r"\b(en |d'|de )(bois|chêne|métal|acier|aluminium|laiton|cuivre|plastique|verre|céramique|porcelaine|grès|tissu|cuir|carton|liège|béton|marbre|caoutchouc|rotin|contreplaqué|papier)\b",
              "en + материал: en bois, en acier…", words=(10, 35))],
    grammar=[
        Qt("La lampe ___ je t’ai parlé est en verre.", ["dont", "que", "qui", "où"], "Лампа, о которой я тебе говорила, из стекла."),
        Qt("Cette table ___ été fabriquée en 1950.", ["a", "est", "avait eu", "sera"], "Этот стол был сделан в 1950 году."),
        Qt("C’est l’atelier ___ mon grand-père travaillait.", ["où", "que", "dont", "qui"], "Это мастерская, где работал мой дедушка."),
        Qt("L’aluminium est ___ léger que l’acier.", ["plus", "plus de", "le plus", "autant"], "Алюминий легче стали."),
    ],
    wtext={"intro": "Сегодня в каркас — материалы (кусок в упражнениях) и то, откуда у тебя предмет.",
           "micro": [P(1, "Микрозадание: где ты его купила или кто тебе его подарил и когда — в passé composé.", "Je l'ai achetée dans un petit magasin de design à Amsterdam, il y a deux ans",
                       r"\b(acheté|achetée|trouvé|trouvée|reçu|reçue|offert|offerte|choisi|choisie)\b", "je l’ai acheté / on me l’a offert", words=(8, 30))]},
    wrap={"task": "Доделай недоделанное. Потом обойди квартиру и назови вслух материал 10 предметов: en bois, en métal…",
          "can": ["назвать 15 материалов: le bois, l’acier, le verre…", "сказать, из чего сделан предмет: en + материал", "описать свойства: solide, léger, fragile, recyclable"]},
    tcf=tcf_series(1, 45),
    links=[["Ikonet: сталь и металлы", IK + "bricolage-et-jardinage/bricolage/materiaux-de-base/acier.php"],
           ["Ikonet: древесные материалы", IK + "bricolage-et-jardinage/bricolage/bois/derives-du-bois.php"],
           ["Ikonet: отделочные материалы", IK + "bricolage-et-jardinage/bricolage/materiaux-de-revetement.php"]],
    intro=WEEK)
D82["type"] = "разгрузка"
DAYS.append(D82)

# ================================================================ 05.01 · урок 8.3 · мастерская
D83, W83 = lesson(
    "2027-01-05", 8, "8.3", "light", "Мастерская и инструменты",
    [("Мастерская", [
        V("un atelier", "мастерская", "Le jeudi, je travaille dans l’atelier de l’école.", "По четвергам я работаю в школьной мастерской."),
        V("un établi", "верстак", "Pose la planche sur l’établi.", "Положи доску на верстак."),
        V("une planche", "доска", "Il faut une planche épaisse pour l’étagère.", "Для полки нужна толстая доска."),
        V("un outil", "инструмент", "Range chaque outil à sa place.", "Клади каждый инструмент на своё место."),
        V("une boîte à outils", "ящик с инструментами", "Ma boîte à outils est sous le lit.", "Мой ящик с инструментами под кроватью."),
    ]), ("Инструменты", [
        V("un marteau", "молоток", "Passe-moi le marteau, s’il te plaît.", "Передай мне молоток, пожалуйста."),
        V("un tournevis", "отвёртка", "Il me faut un tournevis pour ouvrir la boîte.", "Мне нужна отвёртка, чтобы открыть коробку."),
        V("une scie", "пила", "Avec cette scie, on coupe le bois très proprement.", "Этой пилой дерево режется очень аккуратно."),
        V("une perceuse", "дрель", "La perceuse fait trop de bruit le soir.", "Дрель слишком шумит по вечерам."),
        V("une ponceuse", "шлифовальная машинка", "Je passe la ponceuse sur le plateau.", "Я прохожусь по столешнице шлифмашинкой."),
        V("le papier de verre", "наждачная бумага", "Utilise du papier de verre fin pour finir.", "В конце используй мелкую наждачку.", form="papier de verre"),
        V("une pince", "плоскогубцы, щипцы", "Tiens le fil avec la pince.", "Держи провод плоскогубцами."),
        V("une règle", "линейка", "Trace la ligne avec une règle en métal.", "Проведи линию металлической линейкой."),
        V("une équerre", "угольник", "Vérifie l’angle avec l’équerre.", "Проверь угол угольником."),
    ]), ("Крепёж", [
        V("une vis", "шуруп, винт", "Il manque une vis pour fixer le pied.", "Не хватает одного шурупа, чтобы закрепить ножку."),
        V("un clou", "гвоздь", "J’ai planté un clou dans le mur.", "Я вбила гвоздь в стену."),
        V("la colle", "клей", "Mets un peu de colle sur les bords.", "Нанеси немного клея на края."),
        V("un trou", "отверстие", "Le trou est trop grand pour la vis.", "Отверстие слишком большое для шурупа."),
    ]), ("Действия в мастерской", [
        V("scier", "пилить", "On scie la planche en deux.", "Доску распиливают пополам.", form="scie"),
        V("percer", "сверлить", "Il faut percer un trou dans le mur.", "Нужно просверлить отверстие в стене."),
        V("poncer", "шлифовать", "Je ponce le bois avant de le peindre.", "Я шлифую дерево перед покраской.", form="ponce"),
        V("visser", "привинчивать", "Visse les quatre pieds sous la table.", "Привинти четыре ножки под стол.", form="Visse"),
        V("coller", "клеить", "On colle les deux pièces et on attend une heure.", "Две детали склеивают и ждут час.", form="colle"),
        V("assembler", "собирать (из частей)", "Il a fallu deux heures pour assembler l’étagère.", "Чтобы собрать стеллаж, понадобилось два часа."),
        V("fixer", "закреплять", "On fixe l’étagère au mur avec des vis.", "Полку крепят к стене шурупами.", form="fixe"),
    ])],
    {"title": "Mon premier jour à l’atelier bois",
     "who": "Рассказ студентки о первом дне в столярной мастерской. Написан для урока.",
     "pre": C("« Mon premier jour à l’atelier bois ». О чём текст?", ["о первом дне в столярной мастерской", "о покупке мебели", "о прогулке в лесу", "о работе в магазине инструментов"]),
     "text": "Hier, j’ai passé ma première journée dans l’atelier bois de l’école. Le technicien nous a d’abord montré chaque outil : le marteau, la scie, "
             "le tournevis, la perceuse et la ponceuse. Puis nous avons fabriqué un petit tabouret. J’ai mesuré la planche avec une règle et une équerre, puis "
             "je l’ai sciée. Ensuite, il a fallu percer quatre trous pour les pieds. Je n’ai pas utilisé de clous : on a assemblé le tabouret avec des vis et un peu "
             "de colle. À la fin, j’ai poncé l’assise avec du papier de verre. Le résultat n’est pas parfait, mais je suis fière : c’est le premier objet que j’ai "
             "fait de mes mains !",
     "ru": "Вчера я провела свой первый день в столярной мастерской школы. Техник сначала показал нам каждый инструмент: молоток, пилу, отвёртку, дрель и шлифмашинку. "
           "Потом мы сделали маленький табурет. Я измерила доску линейкой и угольником, потом распилила её. Затем нужно было просверлить четыре отверстия для ножек. "
           "Гвозди я не использовала: табурет собрали на шурупах и немного клея. В конце я отшлифовала сиденье наждачной бумагой. Результат не идеален, но я горжусь: "
           "это первый предмет, который я сделала своими руками!",
     "quiz": [
         Q("Qu’est-ce que les étudiants ont fabriqué ?", ["un petit tabouret", "une étagère", "une boîte à outils", "une table basse"]),
         Q("Avec quoi a-t-on assemblé le tabouret ?", ["avec des vis et de la colle", "avec des clous", "seulement avec de la colle", "avec des clous et des vis"]),
         Q("Qu’a-t-elle fait à la fin ?", ["elle a poncé l’assise", "elle a peint le tabouret", "elle a percé des trous", "elle a rangé les outils"]),
         VF("Le technicien a montré les outils avant le travail.", 0),
         VF("Le tabouret est parfait.", 1),
         VF("Elle retournera à l’atelier la semaine prochaine.", 2),
     ],
     "hunt": ["atelier", "outil", "marteau", "scie", "tournevis", "perceuse", "ponceuse", "planche", "règle", "équerre", "sciée", "percer", "trous", "clous",
              "assemblé", "vis", "colle", "poncé", "papier"],
     "chunks": [["passer une journée", "провести день"], ["d’abord… puis… ensuite… à la fin", "сначала… потом… затем… в конце"], ["il a fallu", "пришлось, понадобилось"],
                ["de mes mains", "своими руками"], ["être fière de", "гордиться"], ["le résultat n’est pas parfait", "результат не идеален"]]},
    "инструменты и действия",
    prev=W82, pool=W82,
    extra=[
        T("Мне нужна отвёртка и два шурупа.", "J’ai besoin d’un tournevis et de deux vis.", "Il me faut un tournevis et deux vis."),
        T("Сначала я отшлифовала доску, потом покрасила её.", "D’abord, j’ai poncé la planche, puis je l’ai peinte.", "D’abord j’ai poncé la planche, puis je l’ai peinte.",
          "J’ai d’abord poncé la planche, puis je l’ai peinte."),
        Qt("TCF · Pour faire un trou dans le mur, on utilise une ___ .", ["perceuse", "ponceuse", "scie", "règle"], "Чтобы сделать отверстие в стене, используют дрель."),
        Dt("On a assemblé le tabouret avec des vis.", "Табурет собрали на шурупах."),
        Ot("Собери: «Закрепи полку на стене»", ["Fixe", "l’étagère", "au", "mur"], "Fixe l’étagère au mur.", "Закрепи полку на стене."),
    ],
    pieces=[P(4, "Как пользуются твоим предметом: две фразы — для чего он и когда ты им пользуешься. Il sert à… / On s’en sert pour…",
              "Elle sert à éclairer mon bureau. Je l'utilise surtout le soir, quand je dessine",
              r"\b(sert à|servent à|on s'en sert|permet de|permettent de|je l'utilise|on l'utilise|je m'en sers)", "il sert à… / on s’en sert pour…", words=(10, 35))],
    grammar=[
        Qt("Hier, nous ___ un tabouret à l’atelier.", ["avons fabriqué", "sommes fabriqués", "fabriquerons", "avons fabriquer"], "Вчера мы сделали табурет в мастерской."),
        Qt("Il faut que tu ___ la planche avant de la peindre.", ["ponces", "ponceras", "ponçais", "poncer"], "Тебе нужно отшлифовать доску перед покраской."),
        Qt("Le tabouret ___ j’ai fabriqué n’est pas parfait.", ["que", "qui", "dont", "où"], "Табурет, который я сделала, не идеален."),
        Qt("Si j’avais une perceuse, je ___ l’étagère moi-même.", ["fixerais", "fixerai", "fixais", "fixe"], "Если бы у меня была дрель, я бы сама повесила полку."),
    ],
    wtext={"intro": "Сегодня в каркас — как пользуются предметом (кусок в упражнениях) и как он собран.",
           "micro": [P(3, "Микрозадание: как собран предмет — пассив: les pièces sont vissées / collées / assemblées.", "Les pièces sont assemblées avec des vis, sans colle",
                       r"\b(est|sont|a été|ont été) (vissé|collé|assemblé|cloué|soudé|fixé|cousu|moulé|tissé|imprimé)(e|s|es)?\b", "est / sont + vissé, collé, assemblé", words=(6, 25))]},
    wrap={"task": "Доделай недоделанное. Расскажи вслух, как собрать простую полку: d’abord… puis… ensuite… à la fin.",
          "can": ["назвать 10 инструментов мастерской", "описать действия: scier, percer, poncer, visser, coller", "рассказать по шагам, как сделан предмет"]},
    tcf=tcf_series(2, 45),
    links=[["Ikonet: мастерская и инструменты", IK + "bricolage-et-jardinage/bricolage/"],
           ["Ikonet: разметка и измерение", IK + "bricolage-et-jardinage/bricolage/menuiserie-instruments-de-tracage-et-de-mesure.php"],
           ["Ikonet: шлифовальная машинка", IK + "bricolage-et-jardinage/bricolage/menuiserie-outils-pour-faconner/ponceuse-excentrique.php"]],
    intro=WEEK)
D83["type"] = "разгрузка"
DAYS.append(D83)

# ================================================================ 06.01 · урок 8.4 · цвет и фактура
D84, W84 = lesson(
    "2027-01-06", 8, "8.4", "light", "Цвет, фактура и отделка",
    [("Цвет", [
        V("une couleur", "цвет", "Quelle est ta couleur préférée ?", "Какой твой любимый цвет?"),
        V("une teinte", "оттенок, тон", "Le bois a une teinte chaude.", "У дерева тёплый оттенок."),
        V("une nuance", "нюанс, оттенок", "Il y a plusieurs nuances de vert dans ce tissu.", "В этой ткани несколько оттенков зелёного.", form="nuances"),
        V("clair / claire", "светлый", "Je préfère le bois clair.", "Я предпочитаю светлое дерево.", form="clair"),
        V("foncé / foncée", "тёмный", "Le cuir est devenu plus foncé avec le temps.", "Кожа со временем стала темнее.", form="foncé"),
        V("vif / vive", "яркий", "Les enfants aiment les couleurs vives.", "Дети любят яркие цвета.", form="vives"),
        V("pastel", "пастельный", "La chambre est peinte en rose pastel.", "Спальня покрашена в пастельно-розовый."),
        V("uni / unie", "однотонный", "Je cherche un tissu uni, sans motif.", "Я ищу однотонную ткань, без узора.", form="uni"),
        V("un motif", "узор, рисунок", "Le motif du tapis est géométrique.", "Узор ковра геометрический."),
    ]), ("Фактура", [
        V("la texture", "фактура, текстура", "J’aime la texture du lin.", "Мне нравится фактура льна."),
        V("lisse", "гладкий", "La surface est parfaitement lisse.", "Поверхность идеально гладкая."),
        V("rugueux / rugueuse", "шероховатый", "Le béton brut est rugueux au toucher.", "Необработанный бетон шершавый на ощупь.", form="rugueux"),
        V("doux / douce", "мягкий (на ощупь)", "Ce plaid est très doux.", "Этот плед очень мягкий.", form="doux"),
        V("au toucher", "на ощупь", "Le grès est agréable au toucher.", "Каменная керамика приятна на ощупь."),
        V("mat / mate", "матовый", "Je préfère une finition mate.", "Я предпочитаю матовую отделку.", form="mate"),
        V("brillant / brillante", "блестящий, глянцевый", "La laque rend le meuble brillant.", "Лак делает мебель глянцевой.", form="brillant"),
        V("transparent / transparente", "прозрачный", "La bouteille est en verre transparent.", "Бутылка из прозрачного стекла.", form="transparent"),
        V("opaque", "непрозрачный", "Le verre opaque cache le contenu de la boîte.", "Непрозрачное стекло скрывает содержимое коробки."),
    ]), ("Отделка", [
        V("la finition", "отделка", "La finition de ce meuble est très soignée.", "Отделка этой мебели очень тщательная."),
        V("le vernis", "лак (прозрачный)", "Une couche de vernis protège le bois.", "Слой лака защищает дерево."),
        V("la peinture", "краска; живопись", "La peinture n’est pas encore sèche.", "Краска ещё не высохла."),
        V("une couche", "слой", "Il faut deux couches de peinture.", "Нужно два слоя краски.", form="couches"),
        V("brut / brute", "необработанный, сырой", "Le bois est resté brut, sans vernis.", "Дерево осталось необработанным, без лака.", form="brut"),
        V("poli / polie", "отполированный", "La pierre polie brille comme un miroir.", "Полированный камень блестит, как зеркало.", form="polie"),
        V("peindre", "красить", "On va peindre la chaise en jaune.", "Мы покрасим стул в жёлтый."),
    ])],
    {"title": "Fiche produit : la chaise « Nuage »",
     "who": "Описание товара в интернет-магазине дизайна. Написано для урока.",
     "pre": C("« Fiche produit : la chaise Nuage ». Что это за текст?", ["описание товара в магазине", "отзыв покупателя", "инструкция по сборке", "статья о дизайнере"]),
     "text": "La chaise « Nuage » est fabriquée en bois de frêne, avec une finition mate. Le bois reste clair, mais une couche de vernis naturel le protège de l’eau. "
             "L’assise est recouverte d’un tissu uni, très doux au toucher, disponible en six couleurs : trois teintes pastel et trois couleurs vives. Les pieds sont "
             "en métal laqué, brillant et parfaitement lisse. Pour le jardin, la chaise existe aussi en métal brut : sa texture est un peu rugueuse, et elle prend une "
             "belle patine avec le temps. Entretien : un chiffon humide suffit. Ne mettez pas de peinture sur le vernis : la garantie ne fonctionnerait plus.",
     "ru": "Стул «Облако» сделан из ясеня, с матовой отделкой. Дерево остаётся светлым, а слой натурального лака защищает его от воды. Сиденье обтянуто однотонной тканью, "
           "очень мягкой на ощупь; есть шесть цветов: три пастельных оттенка и три ярких цвета. Ножки из лакированного металла, блестящие и идеально гладкие. Для сада "
           "стул есть и из необработанного металла: его фактура немного шершавая, и со временем он покрывается красивой патиной. Уход: достаточно влажной тряпки. "
           "Не наносите краску поверх лака: гарантия перестанет действовать.",
     "quiz": [
         Q("En quoi est la chaise « Nuage » ?", ["en bois de frêne", "en métal brut", "en plastique", "en rotin"]),
         Q("Combien de couleurs propose-t-on pour le tissu ?", ["six", "trois", "deux", "une seule"]),
         Q("Que se passe-t-il avec la version en métal brut ?", ["elle prend une patine avec le temps", "elle devient brillante", "elle change de couleur chaque année", "elle rouille tout de suite"]),
         VF("Le vernis protège le bois de l’eau.", 0),
         VF("Les pieds de la chaise sont rugueux.", 1),
         VF("La chaise est fabriquée en France.", 2),
     ],
     "hunt": ["finition", "mate", "clair", "couche", "vernis", "uni", "doux", "toucher", "couleurs", "teintes", "pastel", "vives", "brillant", "lisse", "brut",
              "texture", "rugueuse", "peinture"],
     "chunks": [["être recouvert de", "быть обтянутым, покрытым"], ["disponible en", "есть в (цветах, размерах)"], ["prendre une patine", "покрываться патиной"],
                ["avec le temps", "со временем"], ["un chiffon humide", "влажная тряпка"], ["suffire", "быть достаточным"]]},
    "цвет, фактура и отделка",
    prev=W83, pool=W83,
    extra=[
        T("Мне нравится матовая отделка.", "J’aime la finition mate.", "J’aime les finitions mates."),
        T("Ткань очень мягкая на ощупь.", "Le tissu est très doux au toucher."),
        Qt("TCF · On voit à travers ce verre : il est ___ .", ["transparent", "opaque", "mat", "rugueux"], "Сквозь это стекло всё видно: оно прозрачное."),
        Dt("Il faut deux couches de vernis pour protéger le bois.", "Чтобы защитить дерево, нужно два слоя лака."),
        Ot("Собери: «Столешница гладкая и блестящая»", ["Le plateau", "est", "lisse", "et brillant"], "Le plateau est lisse et brillant.", "Столешница гладкая и блестящая."),
    ],
    pieces=[P(2, "Цвет и фактура твоего предмета: две фразы — какой цвет, какая поверхность на ощупь.",
              "Elle est vert foncé, avec une finition mate. Au toucher, le métal est froid et très lisse",
              r"\b(mat|mate|brillant|brillante|lisse|rugueux|rugueuse|doux|douce|transparent|transparente|opaque|satiné|satinée|poli|polie|brut|brute|clair|claire|foncé|foncée|vif|vive|pastel|uni|unie)s?\b",
              "слово фактуры или цвета: mat, lisse, foncé…", words=(10, 35))],
    grammar=[
        Qt("Ce ___ me plaît, c’est la couleur.", ["qui", "que", "dont", "où"], "Что мне нравится, так это цвет."),
        Qt("Ce ___ j’aime, c’est la texture.", ["que", "qui", "dont", "où"], "Что я люблю, так это фактура."),
        Qt("La chaise ___ peinte en jaune la semaine dernière.", ["a été", "a", "est été", "avait"], "Стул покрасили в жёлтый на прошлой неделе."),
        Qt("Elle préfère les couleurs ___ .", ["vives", "vifs", "vive", "vif"], "Она предпочитает яркие цвета."),
    ],
    wtext={"intro": "Сегодня в каркас — цвет и фактура (кусок в упражнениях) и первая фраза мнения.",
           "micro": [P(5, "Микрозадание: что тебе в нём нравится — Ce que j’aime, c’est… / Ce qui me plaît, c’est…",
                       "Ce que j'aime, c'est la couleur. Ce qui me plaît aussi, c'est sa simplicité",
                       r"\bce (que j'aime|qui me plaît|qui me plait)", "ce que j’aime / ce qui me plaît", words=(8, 30))]},
    wrap={"task": "Доделай недоделанное. Возьми 5 предметов на столе и опиши каждый тремя словами: цвет, фактура, отделка.",
          "can": ["назвать цвет и оттенок: clair, foncé, vif, pastel", "описать поверхность: lisse, rugueux, mat, brillant", "говорить об отделке: le vernis, une couche, brut, poli"]},
    tcf=tcf_series(3, 45),
    links=[["Ikonet: отделочные материалы", IK + "bricolage-et-jardinage/bricolage/materiaux-de-revetement.php"],
           ["Ikonet: графические искусства", IK + "arts-et-architecture/arts-graphiques/"]],
    intro=WEEK)
D84["type"] = "разгрузка"
DAYS.append(D84)

# ================================================================ 07.01 · урок 8.5 · размеры
D85, W85 = lesson(
    "2027-01-07", 8, "8.5", "light", "Размеры и измерения",
    [("Размеры", [
        V("la hauteur", "высота", "La hauteur de la table est de 75 centimètres.", "Высота стола — 75 сантиметров."),
        V("la largeur", "ширина", "Mesure la largeur de la porte.", "Измерь ширину двери."),
        V("la longueur", "длина", "Le canapé fait deux mètres de longueur.", "Длина дивана — два метра."),
        V("la profondeur", "глубина", "L’étagère a une profondeur de 30 centimètres.", "Глубина полки — 30 сантиметров."),
        V("l’épaisseur", "толщина", "L’épaisseur de la planche est de deux centimètres.", "Толщина доски — два сантиметра.", g="f"),
        V("le diamètre", "диаметр", "Le diamètre de l’assiette est de 24 centimètres.", "Диаметр тарелки — 24 сантиметра."),
        V("la dimension", "размер, измерение", "Note les dimensions de chaque pièce.", "Запиши размеры каждой детали.", form="dimensions"),
        V("faire … de haut", "быть высотой …", "La lampe fait 40 centimètres de haut.", "Лампа высотой 40 сантиметров.", form="de haut"),
    ]), ("Единицы и вес", [
        V("un centimètre", "сантиметр", "Il manque un centimètre.", "Не хватает одного сантиметра."),
        V("un millimètre", "миллиметр", "La précision est d’un millimètre.", "Точность — один миллиметр."),
        V("le poids", "вес", "Le poids du sac ne doit pas dépasser sept kilos.", "Вес сумки не должен превышать семи килограммов."),
        V("peser", "весить", "Cette chaise pèse trois kilos.", "Этот стул весит три килограмма.", form="pèse"),
        V("mesurer", "измерять; иметь размер", "Il mesure le mur avec un mètre ruban.", "Он измеряет стену рулеткой.", form="mesure"),
        V("un mètre ruban", "рулетка", "Le mètre ruban est dans la boîte à outils.", "Рулетка в ящике с инструментами."),
        V("environ", "примерно", "La boîte fait environ dix centimètres.", "Коробка примерно десять сантиметров."),
    ]), ("Место и формат", [
        V("la taille", "размер, величина", "Ce sac existe en trois tailles.", "Эта сумка бывает трёх размеров.", form="tailles"),
        V("l’échelle", "масштаб", "La maquette est à l’échelle un dixième.", "Макет в масштабе одна десятая.", g="f"),
        V("compact / compacte", "компактный", "Ce vélo pliant est très compact.", "Этот складной велосипед очень компактный.", form="compact"),
        V("encombrant / encombrante", "громоздкий", "Ce fauteuil est beau mais encombrant.", "Это кресло красивое, но громоздкое.", form="encombrant"),
        V("pliable", "складной", "J’ai acheté une table pliable pour le balcon.", "Я купила складной стол для балкона."),
        V("empilable", "штабелируемый (ставится друг на друга)", "Les chaises sont empilables : on peut en ranger dix dans un coin.",
          "Стулья ставятся друг на друга: десять можно убрать в угол.", form="empilables"),
        V("la place", "место", "Ce meuble prend trop de place.", "Эта мебель занимает слишком много места."),
        V("un format", "формат", "Le carnet existe en format A5.", "Блокнот есть в формате A5."),
        V("la contenance", "вместимость", "La carafe a une contenance d’un litre.", "Вместимость графина — один литр."),
    ])],
    {"title": "À vendre : table pliable",
     "who": "Объявление о продаже на сайте объявлений. Написано для урока: в нём все размеры предмета.",
     "pre": C("« À vendre : table pliable ». Что это?", ["объявление о продаже", "инструкция по сборке", "реклама мебельной фабрики", "письмо другу"]),
     "text": "À vendre : table pliable en contreplaqué, presque neuve. Dimensions : 120 centimètres de longueur et 70 de largeur ; elle fait 74 centimètres de haut. "
             "L’épaisseur du plateau est de deux centimètres. Elle pèse environ huit kilos, donc on peut la porter seule. Pliée, elle est très compacte : avec une "
             "profondeur de dix centimètres seulement, elle ne prend presque pas de place derrière une porte. Avec la table, je donne quatre tabourets empilables. "
             "Parfait pour un petit appartement, où un meuble encombrant est un vrai problème. Prix : 60 euros. Attention : mesurez votre voiture avant de venir, "
             "la table ne passe pas dans un coffre de petite taille !",
     "ru": "Продаётся: складной стол из фанеры, почти новый. Размеры: длина 120 сантиметров, ширина 70; высота 74 сантиметра. Толщина столешницы — два сантиметра. "
           "Весит примерно восемь килограммов, так что его можно нести одной. В сложенном виде он очень компактный: глубина всего десять сантиметров, почти не занимает "
           "места за дверью. Вместе со столом отдаю четыре табурета, которые ставятся друг на друга. Идеально для маленькой квартиры, где громоздкая мебель — настоящая "
           "проблема. Цена: 60 евро. Внимание: измерьте машину, прежде чем приезжать, — стол не влезает в маленький багажник!",
     "quiz": [
         Q("Combien pèse la table ?", ["environ huit kilos", "deux kilos", "soixante kilos", "dix kilos"]),
         Q("Que donne le vendeur avec la table ?", ["quatre tabourets empilables", "une chaise pliable", "un mètre ruban", "un plateau en marbre"]),
         Q("Pourquoi faut-il mesurer sa voiture ?", ["la table ne passe pas dans un petit coffre", "la table est très lourde", "le vendeur habite loin", "la table n’est pas pliable"]),
         VF("La table est neuve.", 1),
         VF("Pliée, la table a une profondeur de dix centimètres.", 0),
         VF("Le vendeur déménage à l’étranger.", 2),
     ],
     "hunt": ["dimensions", "centimètres", "longueur", "largeur", "haut", "épaisseur", "pèse", "environ", "compacte", "profondeur", "place", "empilables",
              "encombrant", "mesurez", "taille"],
     "chunks": [["à vendre", "продаётся"], ["presque neuf / neuve", "почти новый"], ["porter seul(e)", "нести в одиночку"], ["ne prendre presque pas de place", "почти не занимать места"],
                ["un coffre", "багажник"], ["un vrai problème", "настоящая проблема"]]},
    "размеры и место",
    prev=W84, pool=W84,
    extra=[
        T("Высота стола — 75 сантиметров.", "La hauteur de la table est de 75 centimètres.", "La table fait 75 centimètres de haut."),
        T("Этот стул весит три килограмма.", "Cette chaise pèse trois kilos.", "Cette chaise pèse trois kilogrammes."),
        Qt("TCF · Ce canapé est trop grand pour notre salon, il est vraiment ___ .", ["encombrant", "pliable", "compact", "léger"],
           "Этот диван слишком большой для нашей гостиной, он правда громоздкий."),
        Dt("L’étagère fait deux mètres de long et trente centimètres de profondeur.", "Полка длиной два метра и глубиной тридцать сантиметров."),
        Ot("Собери: «Лампа высотой 40 сантиметров»", ["La lampe", "fait", "40 centimètres", "de haut"], "La lampe fait 40 centimètres de haut.", "Лампа высотой 40 сантиметров."),
    ],
    pieces=[P(2, "Размеры твоего предмета: две фразы — высота или ширина, вес и сколько места он занимает.",
              "Elle fait environ 45 centimètres de haut et pèse un kilo. Elle est compacte et ne prend pas de place",
              r"\b\d+ ?(cm|centimètres|mm|millimètres|mètres?|kilos?|kg|grammes|g)\b|\b(hauteur|largeur|longueur|profondeur|diamètre|poids|pèse|mesure|de haut|de large|de long)\b",
              "размер: … centimètres / pèse… / fait … de haut", words=(10, 35))],
    grammar=[
        Qt("Ma table est ___ grande que la tienne.", ["plus", "plus de", "le plus", "autant"], "Мой стол больше твоего."),
        Qt("C’est la chaise la ___ légère du magasin.", ["plus", "moins de", "très", "autant"], "Это самый лёгкий стул в магазине."),
        Qt("Il a acheté des tabourets et il ___ a donné deux à sa sœur.", ["en", "y", "les", "leur"], "Он купил табуреты и два отдал сестре."),
        Qt("Si la table était plus petite, elle ___ dans la voiture.", ["passerait", "passera", "passait", "passe"], "Если бы стол был меньше, он поместился бы в машину."),
    ],
    wtext={"intro": "Сегодня в каркас — размеры (кусок в упражнениях) и когда ты пользуешься предметом.",
           "micro": [P(4, "Микрозадание: где и когда ты им пользуешься — Je l’utilise quand… / Je la prends partout…",
                       "Je l'utilise quand je travaille tard. Le week-end, je la prends sur le balcon",
                       r"\b(quand|chaque|tous les|le matin|le soir|partout|le week-end)\b", "quand… / tous les jours / le soir", words=(8, 30))]},
    wrap={"task": "Доделай недоделанное. Измерь рулеткой (или на глаз) 3 предмета и запиши их размеры по-французски: elle fait … de haut.",
          "can": ["назвать размеры: la hauteur, la largeur, la profondeur, l’épaisseur", "сказать размер и вес: elle fait 40 cm de haut, elle pèse 2 kilos",
                  "сказать, сколько места занимает вещь: compact, encombrant, pliable"]},
    tcf=tcf_series(4, 45),
    links=[["Ikonet: измерение длины", IK + "science/appareils-de-mesure/mesure-de-la-longueur.php"],
           ["Ikonet: разметка и измерение в мастерской", IK + "bricolage-et-jardinage/bricolage/menuiserie-instruments-de-tracage-et-de-mesure.php"]],
    intro=WEEK)
D85["type"] = "разгрузка"
DAYS.append(D85)

# ================================================================ 08.01 · урок 8.6 · мебель и части предметов
D86, W86 = lesson(
    "2027-01-08", 8, "8.6", "light", "Мебель и части предметов",
    [("Мебель и свет", [
        V("un meuble", "предмет мебели", "Ce meuble vient de chez ma grand-mère.", "Эта мебель от моей бабушки."),
        V("un tabouret", "табурет", "Je m’assieds sur un tabouret pour dessiner.", "Я сажусь на табурет, чтобы рисовать."),
        V("un fauteuil", "кресло", "Le fauteuil est près de la fenêtre.", "Кресло стоит у окна."),
        V("un canapé", "диван", "Le canapé est trop grand pour le salon.", "Диван слишком большой для гостиной."),
        V("une étagère", "полка, стеллаж", "Mes livres sont sur l’étagère.", "Мои книги на полке."),
        V("une armoire", "шкаф (платяной)", "L’armoire est pleine de vêtements.", "Шкаф полон одежды."),
        V("un luminaire", "светильник", "Le luminaire au-dessus de la table est en papier.", "Светильник над столом бумажный."),
        V("un abat-jour", "абажур", "L’abat-jour est en tissu blanc.", "Абажур из белой ткани."),
    ]), ("Части стула и стола", [
        V("le pied", "ножка", "Un pied de la chaise est cassé.", "Одна ножка стула сломана."),
        V("le dossier", "спинка", "Le dossier est un peu trop droit.", "Спинка слишком прямая."),
        V("l’assise", "сиденье", "L’assise est en cuir.", "Сиденье кожаное.", g="f"),
        V("l’accoudoir", "подлокотник", "Je pose mon bras sur l’accoudoir.", "Я кладу руку на подлокотник.", g="m"),
        V("un tiroir", "выдвижной ящик", "Les clés sont dans le tiroir du bureau.", "Ключи в ящике письменного стола."),
        V("le plateau", "столешница", "Le plateau de la table est en marbre.", "Столешница из мрамора."),
        V("une charnière", "петля (дверная)", "La porte de l’armoire a besoin d’une nouvelle charnière.", "Дверце шкафа нужна новая петля."),
    ]), ("Части вещей", [
        V("une poignée", "ручка (двери, ящика)", "La poignée du tiroir est en laiton.", "Ручка ящика латунная."),
        V("un manche", "рукоятка", "Le couteau a un manche en bois.", "У ножа деревянная рукоятка."),
        V("une anse", "ручка (чашки, корзины)", "L’anse de la tasse est trop petite pour mes doigts.", "Ручка чашки слишком маленькая для моих пальцев."),
        V("un couvercle", "крышка", "Ferme bien le couvercle de la boîte.", "Хорошо закрой крышку коробки."),
        V("un bouchon", "пробка, колпачок", "Le bouchon de la bouteille est en liège.", "Пробка бутылки из пробкового дерева."),
        V("une bouilloire", "чайник (электрический)", "La bouilloire électrique chauffe l’eau en deux minutes.", "Электрочайник греет воду за две минуты."),
        V("une carafe", "графин", "La carafe est sur la table.", "Графин стоит на столе."),
        V("un vase", "ваза", "J’ai mis les fleurs dans un vase.", "Я поставила цветы в вазу."),
    ])],
    {"title": "J’ai testé : la bouilloire « Arc »",
     "who": "Отзыв в блоге о дизайне. Написан для урока: в нём части предметов.",
     "pre": C("« J’ai testé : la bouilloire Arc ». Что это за текст?", ["отзыв о предмете", "реклама кофе", "инструкция по ремонту", "новость о заводе"]),
     "text": "Depuis un mois, j’utilise la bouilloire « Arc » d’une jeune marque lyonnaise. Le corps est en acier mat et le couvercle s’ouvre avec un petit bouton. "
             "Ce qui me plaît, c’est la poignée : c’est un grand arc en bois, comme l’anse d’un panier. On la tient bien, même avec des mains mouillées. La base "
             "est plus large que le sommet, donc la bouilloire est très stable sur la table. Petit défaut : le couvercle n’a pas de charnière, il se retire "
             "complètement, et on peut le perdre ! Sur mon étagère, elle ressemble plus à un vase qu’à un appareil électrique. Prix : 89 euros. Je la recommande, "
             "mais il faudrait une version plus petite pour les studios.",
     "ru": "Уже месяц я пользуюсь чайником «Arc» молодого лионского бренда. Корпус из матовой стали, крышка открывается маленькой кнопкой. Что мне нравится, так это "
           "ручка: это большая деревянная дуга, как ручка корзины. Её удобно держать даже мокрыми руками. Основание шире верха, поэтому чайник очень устойчиво стоит на "
           "столе. Небольшой недостаток: у крышки нет петли, она снимается полностью, и её можно потерять! На моей полке он больше похож на вазу, чем на электроприбор. "
           "Цена: 89 евро. Рекомендую, но нужна версия поменьше для студий.",
     "quiz": [
         Q("En quoi est la poignée de la bouilloire ?", ["en bois", "en acier", "en plastique", "en verre"]),
         Q("Pourquoi la bouilloire est-elle stable ?", ["sa base est plus large que le sommet", "elle est très lourde", "elle a quatre pieds", "elle est en bois"]),
         Q("Quel est le défaut de la bouilloire ?", ["on peut perdre le couvercle", "elle chauffe lentement", "elle est trop chère", "la poignée est trop petite"]),
         VF("L’auteur utilise la bouilloire depuis un an.", 1),
         VF("La marque vient de Lyon.", 0),
         VF("La bouilloire existe en trois couleurs.", 2),
     ],
     "hunt": ["bouilloire", "couvercle", "poignée", "anse", "charnière", "étagère", "vase"],
     "chunks": [["une jeune marque", "молодой бренд"], ["tenir bien", "хорошо держать(ся)"], ["des mains mouillées", "мокрые руки"], ["un petit défaut", "небольшой недостаток"],
                ["se retirer complètement", "сниматься полностью"], ["ressembler plus à … qu’à …", "больше походить на …, чем на …"]]},
    "мебель и части предметов",
    prev=W85, pool=W85,
    extra=[
        T("Ручка ящика из латуни.", "La poignée du tiroir est en laiton."),
        T("Спинка стула слишком прямая.", "Le dossier de la chaise est trop droit."),
        Qt("TCF · Pour ouvrir la porte, on tourne la ___ .", ["poignée", "charnière", "anse", "assise"], "Чтобы открыть дверь, поворачивают ручку."),
        Dt("Le fauteuil a deux accoudoirs et un dossier en rotin.", "У кресла два подлокотника и спинка из ротанга."),
        Ot("Собери: «Крышка банки из пробки»", ["Le couvercle", "du pot", "est", "en liège"], "Le couvercle du pot est en liège.", "Крышка банки из пробки."),
    ],
    pieces=[P(3, "Части предмета: две фразы — какие у него части и из чего каждая (le pied, la poignée, le couvercle…).",
              "Le pied est en acier et l'abat-jour en papier. La poignée en bois est agréable au toucher",
              r"\b(le pied|les pieds|le dossier|l'assise|l'accoudoir|le tiroir|le plateau|la charnière|la poignée|le manche|l'anse|le couvercle|le bouchon|l'abat-jour|la base)\b",
              "часть предмета: le pied, la poignée…", words=(10, 35))],
    grammar=[
        Qt("C’est une bouilloire ___ on peut perdre le couvercle.", ["dont", "que", "où", "qui"], "Это чайник, у которого можно потерять крышку."),
        Qt("Il faudrait que la marque ___ une version plus petite.", ["fasse", "fait", "fera", "ferait"], "Нужно, чтобы бренд сделал версию поменьше."),
        Qt("Le fauteuil dans ___ je suis assise vient de chez ma grand-mère.", ["lequel", "laquelle", "qui", "dont"], "Кресло, в котором я сижу, — от бабушки."),
        Qt("En ___ le couvercle, j’ai cassé la charnière.", ["ouvrant", "ouvrir", "ouvert", "ouvre"], "Открывая крышку, я сломала петлю."),
    ],
    wtext={"intro": "Сегодня в каркас — части предмета (кусок в упражнениях) и мнение со сравнением. Завтра финал: соберёшь пост целиком.",
           "micro": [P(5, "Микрозадание: твоё мнение со сравнением — Elle est plus pratique que… / Je la recommande parce que…",
                       "Elle est plus pratique qu'une grande lampe. Je la recommande parce qu'elle est simple et solide",
                       r"\b(plus|moins|aussi) \w+ (que|qu')|\bje (la|le|les) recommande", "plus … que / je la recommande", words=(8, 30))]},
    wrap={"task": "Доделай недоделанное. Завтра финал юнита: перечитай свои куски в шаге «Текст недели».",
          "can": ["назвать мебель: un tabouret, un fauteuil, une étagère, une armoire", "назвать части стула: le pied, le dossier, l’assise, l’accoudoir",
                  "назвать части вещей: la poignée, l’anse, le couvercle, le manche"]},
    tcf=tcf_series(5, 45),
    links=[["Ikonet: части стула", IK + "maison/ameublement-de-la-maison/chaise/parties.php"],
           ["Ikonet: виды кресел", IK + "maison/ameublement-de-la-maison/fauteuil/exemples-de-fauteuils.php"],
           ["Ikonet: мебель для хранения", IK + "maison/ameublement-de-la-maison/meubles-de-rangement.php"],
           ["Ikonet: предметы быта", IK + "maison/ameublement-de-la-maison/articles-menagers.php"]],
    intro=WEEK)
D86["type"] = "разгрузка"
DAYS.append(D86)

# ================================================================ 09.01 · урок 8.7 · финал юнита
DAYS.append(final_day(
    "2027-01-09", 8, "8.7", "Финал юнита: пост о предмете", "120–150",
    {"title": "Чтение: Charlotte Perriand", "book": "Википедия", "part": "статья « Charlotte Perriand »: вступление и годы с Ле Корбюзье",
     "url": WIKI + "Charlotte_Perriand", "label": "Открыть статью",
     "task": "Шарлотта Перриан — одна из главных женщин в истории дизайна мебели. Прочитай вступление и разделы о молодости и работе с Ле Корбюзье. "
             "Не переводи каждое слово: ищи материалы, предметы и даты. Потом ответь на вопросы.",
     "gloss": [["une designer", "дизайнер (о женщине)"], ["l’Union centrale des arts décoratifs", "Центральный союз декоративных искусств (школа)"],
               ["le Salon d’automne", "Осенний салон (выставка в Париже)"], ["l’acier chromé", "хромированная сталь"], ["broder", "вышивать"],
               ["un coussin", "диванная подушка"], ["l’équipement", "оснащение, оборудование"], ["une chaise longue", "шезлонг"],
               ["basculant", "качающийся, откидной"], ["une station de ski", "горнолыжный курорт"]],
     "quiz": [
         C("Où et quand est née Charlotte Perriand ?", ["à Paris, en 1903", "à Lyon, en 1910", "à Paris, en 1925", "à Genève, en 1903"]),
         C("En quels matériaux est le « Bar sous le toit » (1927) ?", ["acier chromé, aluminium et verre", "bois et rotin", "béton et marbre", "tissu et cuir"]),
         C("Que lui dit d’abord Le Corbusier ?", ["« Ici, on ne brode pas des coussins »", "« Bienvenue dans l’atelier »", "« Vous êtes trop jeune »", "« Revenez dans un an »"]),
         C("De quoi est-elle responsable chez Le Corbusier ?", ["du mobilier et de l’équipement", "des plans des maisons", "des affiches", "des finances"]),
         C("Quel grand projet réalise-t-elle de 1967 à 1988 ?", ["la station de ski des Arcs", "un musée à Paris", "une chaise en plastique", "une école de design"]),
     ]},
    film("Abstract : l’art du design — Ilse Crawford",
         "Сезон 1, серия про Ilse Crawford (дизайн интерьеров и предметов). Лови слова юнита: matériaux, texture, lumière, confort, toucher — выпиши 5 фраз в поле ниже."),
    {"intro": "Сайт собрал твои куски за неделю в черновик. Доведи пост до 120–150 слов: предмет, форма, материалы, использование, мнение. "
              "Потом скопируй запрос для Claude, исправь 3 места, которые он отметит, и прочитай текст вслух.",
     "checklist": ["первая фраза: L’objet que je voudrais vous présenter, c’est…", "форма: 2 слова формы (rond, arrondi, cylindrique…)",
                   "минимум 3 материала с en: en bois, en acier…", "цвет или фактура: mat, lisse, foncé…", "размер или вес: elle fait … de haut",
                   "для чего: il sert à… / on s’en sert pour…", "мнение: ce que j’aime, c’est… / je la recommande parce que…",
                   "одна относительная фраза: qui / que / dont", "от 120 до 150 слов"]},
    {"task": "Итог юнита. Отметь, что получается. Слова, которые не держатся, ищи во вкладке «Карточки».",
     "unit": True, "can": ["описать любой предмет на столе за минуту: форма, материал, цвет, размер"]},
    intro="Финал юнита 8. Если на этой неделе ты была в поездке и пропустила уроки, сначала закрой их — финал подождёт."))
DAYS.append(sunday("2027-01-10"))
WORDS = W86
