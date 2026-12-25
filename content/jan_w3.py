# -*- coding: utf-8 -*-
"""Январь, неделя 3: юнит 10 « Portfolio et candidature » (18–24.01).

Каждый будний день — полная симуляция TCF (план «Месяц 4»), лексика — поступление в школу дизайна: портфолио, досье,
письмо, собеседование, работа в команде. Тексты уроков написаны для уроков, школы и люди в них вымышленные.
Подкаст Établi (ENSCI), Sup de Pub, Википедия и Ikonet проверены 25.12.2026. Идентификаторы — ключи прогресса: только дописывать в конец.
"""
from jan_common import (V, P, Q, VF, C, T, Qt, Ot, Dt, IK, WIKI, TCF_URL, LOT, lesson, final_day, sim_step, ext, film, sunday)  # noqa: F401
from units_common import TCF_LOT
from jan_w2 import WORDS as W_PREV

ETABLI = "https://podcasts.apple.com/fr/podcast/%s/id1878626604?i=%d"

UNIT = {
    "id": 10, "name": "Portfolio et candidature",
    "situation": "Поступление в школу дизайна: собрать портфолио, подать досье, написать мотивационное письмо и поговорить с жюри.",
    "can": [
        "рассказать о портфолио: la mise en page, une légende, mettre en valeur",
        "говорить об учёбе и досье: un cursus, une bourse, les frais de scolarité",
        "написать мотивационное письмо с правильным началом и концом",
        "представить проект жюри и ответить на вопросы",
        "рассказать о стажировке и работе в команде: une équipe, un retour, une échéance",
        "собрать письмо на 120–150 слов — письменное задание 2 формата TCF",
    ],
    "task": "Vous souhaitez entrer dans une école de design en France. Vous écrivez une lettre aux membres du jury : présentez-vous, parlez de votre "
            "parcours et d’un projet important, puis expliquez pourquoi vous avez choisi cette école. (120–150 mots)",
    "min": 120, "max": 150, "tcf": 2, "level": "B1+, цель — B2",
    "grammar": "лексика учёбы и поступления, passé composé для опыта, depuis + présent, conditionnel вежливости (je souhaiterais, j’aimerais), "
               "pour + infinitif, вежливые формулы письма",
    "parts": [
        {"n": 1, "fr": "Qui je suis", "ru": "обращение, кто ты и зачем пишешь"},
        {"n": 2, "fr": "Mon parcours", "ru": "учёба, опыт, сильные стороны"},
        {"n": 3, "fr": "Un projet important", "ru": "один проект и твоя роль в нём"},
        {"n": 4, "fr": "Pourquoi cette école", "ru": "что тебя привлекает"},
        {"n": 5, "fr": "La suite", "ru": "планы, благодарность, вежливая концовка"},
    ],
}


def sim(n, part, name):
    """Симуляция + дополнительная часть серии № n из плана «Месяц 4» — по желанию."""
    lot = {**LOT, **TCF_LOT}[n]
    s = sim_step()
    s["links"] = [["По желанию: серия № %d, %s" % (n, name), TCF_URL % lot + "&competence=" + part]]
    return s


CO, SL, CE = ("CO", "Compréhension orale"), ("SL", "Structure de la langue"), ("CE", "Compréhension écrite")
DAYS = []

# ================================================================ 18.01 · урок 10.1 · портфолио
D101, W101 = lesson(
    "2027-01-18", 10, "10.1", "sim", "Портфолио",
    [("Из чего состоит портфолио", [
        V("un portfolio", "портфолио", "Mon portfolio contient quinze pages.", "В моём портфолио пятнадцать страниц."),
        V("la couverture", "обложка", "La couverture doit donner envie d’ouvrir le document.", "Обложка должна вызывать желание открыть документ."),
        V("un sommaire", "содержание, оглавление", "Un sommaire clair aide le lecteur.", "Понятное оглавление помогает читателю."),
        V("un titre", "заголовок", "Chaque projet a un titre court.", "У каждого проекта короткий заголовок."),
        V("une légende", "подпись (к картинке)", "Sous la photo, il y a une légende de deux lignes.", "Под фотографией подпись в две строки."),
        V("une image", "изображение", "Une image vaut parfois mieux qu’un long texte.", "Изображение иногда лучше длинного текста."),
    ]), ("Вёрстка", [
        V("la mise en page", "вёрстка", "La mise en page est simple et claire.", "Вёрстка простая и ясная."),
        V("une grille", "сетка", "J’ai utilisé une grille de six colonnes.", "Я использовала сетку из шести колонок."),
        V("une marge", "поле (страницы)", "Laisse une marge plus large à gauche.", "Оставь поле слева пошире."),
        V("une police de caractères", "шрифт", "J’ai choisi une police de caractères très lisible.", "Я выбрала очень удобочитаемый шрифт."),
        V("le fond", "фон", "Les objets blancs ressortent sur le fond gris.", "Белые предметы выделяются на сером фоне."),
        V("la résolution", "разрешение (изображения)", "La résolution de cette photo est trop basse.", "Разрешение этой фотографии слишком низкое."),
        V("lisible", "удобочитаемый", "Le texte doit rester lisible sur un écran.", "Текст должен оставаться читаемым на экране."),
    ]), ("Отбор проектов", [
        V("sélectionner", "отбирать", "Il faut sélectionner quatre ou cinq projets.", "Нужно отобрать четыре-пять проектов."),
        V("trier", "сортировать, разбирать", "J’ai passé la soirée à trier mes photos.", "Я весь вечер разбирала фотографии."),
        V("un choix", "выбор", "Le choix des projets est difficile.", "Выбор проектов труден."),
        V("mettre en valeur", "показать в выгодном свете", "Cette photo met en valeur la texture du bois.", "Это фото подчёркивает фактуру дерева.", form="met en valeur"),
        V("le fil conducteur", "сквозная идея, красная нить", "Le fil conducteur de mon travail, c’est la lumière.", "Сквозная идея моих работ — свет."),
        V("un processus", "процесс", "Le jury veut voir le processus, pas seulement le résultat.", "Жюри хочет видеть процесс, а не только результат."),
        V("supprimer", "удалять, убирать", "J’ai supprimé deux projets trop scolaires.", "Я убрала два слишком учебных проекта.", form="supprimé"),
    ]), ("Качества портфолио", [
        V("soigné / soignée", "аккуратный, тщательный", "Votre présentation est très soignée.", "Ваша презентация очень аккуратная.", form="soignée"),
        V("aéré / aérée", "с воздухом, не перегруженный", "Je préfère une page aérée avec peu de texte.", "Мне больше нравится страница с воздухом и малым количеством текста.", form="aérée"),
        V("cohérent / cohérente", "цельный, логичный", "L’ensemble est cohérent du début à la fin.", "Всё вместе выглядит цельным от начала до конца.", form="cohérent"),
        V("un lien", "ссылка", "Ajoute un lien vers ton site à la dernière page.", "Добавь на последней странице ссылку на свой сайт."),
    ])],
    {"title": "Quinze pages pour convaincre",
     "who": "Советы преподавательницы школы дизайна в блоге. Написано для урока.",
     "pre": C("« Quinze pages pour convaincre ». De quoi parle ce texte ?", ["du portfolio", "d’un roman", "d’un contrat", "d’un mode d’emploi"]),
     "text": "Chaque année, je lis plus de deux cents portfolios. Mon premier conseil : ne montrez pas tout. Il vaut mieux sélectionner cinq projets forts que "
             "vingt projets moyens. Commencez par trier votre travail et cherchez un fil conducteur : la lumière, le geste, un matériau… Ensuite, pensez à la mise "
             "en page. Une grille simple, une marge généreuse et une seule police de caractères suffisent. Le texte doit rester lisible : une légende de deux "
             "lignes est plus efficace qu’une page entière. Montrez aussi le processus : les croquis, les maquettes et même les erreurs. C’est là que le jury "
             "comprend comment vous pensez. Enfin, faites relire votre sommaire par quelqu’un qui ne connaît pas vos projets. S’il est perdu, le document n’est "
             "pas encore cohérent.",
     "ru": "Каждый год я читаю больше двухсот портфолио. Мой первый совет: не показывайте всё. Лучше отобрать пять сильных проектов, чем двадцать средних. Начните "
           "с разбора своих работ и найдите сквозную идею: свет, движение, материал… Затем подумайте о вёрстке. Достаточно простой сетки, щедрых полей и одного "
           "шрифта. Текст должен оставаться читаемым: подпись в две строки действует лучше, чем целая страница. Покажите и процесс: скетчи, макеты и даже "
           "ошибки. Именно там жюри понимает, как вы думаете. И наконец, дайте прочитать оглавление тому, кто не знает ваших проектов. Если он запутался, "
           "документ ещё не цельный.",
     "quiz": [
         Q("Quel est le premier conseil de l’enseignante ?", ["choisir peu de projets, mais les meilleurs", "montrer tous ses projets", "écrire de longs textes", "utiliser plusieurs polices"]),
         Q("Pourquoi faut-il montrer les erreurs ?", ["pour que le jury comprenne la façon de penser", "pour remplir les pages", "pour faire rire le jury", "parce que c’est obligatoire"]),
         Q("À qui faut-il faire relire le sommaire ?", ["à une personne qui ne connaît pas les projets", "à un membre du jury", "à un graphiste", "à un ancien professeur"]),
         VF("L’enseignante conseille de montrer vingt projets.", 1),
         VF("Une seule police de caractères suffit.", 0),
         VF("L’enseignante préfère les portfolios imprimés.", 2),
     ],
     "hunt": ["portfolios", "sélectionner", "trier", "fil", "mise", "grille", "marge", "police", "lisible", "légende", "processus", "sommaire", "cohérent"],
     "chunks": [["il vaut mieux … que …", "лучше …, чем …"], ["suffire", "быть достаточным"], ["c’est là que", "именно там"], ["faire relire", "дать прочитать (на проверку)"],
                ["être perdu", "запутаться, потеряться"], ["une page entière", "целая страница"]]},
    "портфолио и вёрстка",
    prev=W_PREV, pool=W_PREV,
    extra=[
        T("Моё портфолио содержит пять проектов.", "Mon portfolio contient cinq projets.", "Il y a cinq projets dans mon portfolio."),
        T("Вёрстка простая и ясная.", "La mise en page est simple et claire."),
        Qt("TCF · Sous chaque image, une courte ___ explique le projet.", ["légende", "marge", "grille", "couverture"], "Под каждым изображением короткая подпись объясняет проект."),
        Qt("TCF · Il vaut mieux que tu ___ moins de projets.", ["montres", "montrer", "montreras", "montrerais"], "Лучше, чтобы ты показала меньше проектов."),
        Dt("Le jury veut voir le processus, pas seulement le résultat.", "Жюри хочет видеть процесс, а не только результат."),
        Ot("Собери: «Сквозная идея моих работ — свет»", ["Le fil conducteur", "de mon travail,", "c’est", "la lumière"], "Le fil conducteur de mon travail, c’est la lumière.",
           "Сквозная идея моих работ — свет."),
    ],
    pieces=[P(3, "Проект для письма: две фразы — какой проект из портфолио ты выбрала бы и почему.",
              "Dans mon portfolio, je présente une lampe pliable. Ce projet montre bien ma façon de travailler",
              r"\b(projet|portfolio)\b", "mon projet / dans mon portfolio", words=(10, 35))],
    wtext={"intro": "Новый юнит — новый текст: письмо жюри школы дизайна. Это задание 2 TCF (письмо нескольким людям), 120–150 слов. "
                    "Черновик пригодится и для настоящего мотивационного письма.",
           "micro": [P(1, "Микрозадание: представься и скажи, зачем пишешь — Je m’appelle… / Je vous écris pour… / Je souhaite…",
                       "Je m'appelle Anna et je suis designer. Je vous écris pour vous présenter ma candidature",
                       r"\b(je m'appelle|je suis|je vous écris|je souhaite|je souhaiterais)\b", "je m’appelle… / je vous écris pour…", words=(8, 30))]},
    wrap={"task": "Доделай недоделанное. Открой своё портфолио (или папку с проектами) и назови вслух по-французски 5 вещей: titre, légende, marge…",
          "can": ["назвать части портфолио: la couverture, le sommaire, une légende", "говорить о вёрстке: une grille, une marge, une police de caractères",
                  "объяснить отбор: sélectionner, le fil conducteur, mettre en valeur"]},
    tcf=sim(11, *CO),
    listening=[ext(ETABLI % ("jun-yasumoto-apprendre-exp%C3%A9rimenter-et-construire-son", 1000808218037), "Établi : Jun Yasumoto, construire son parcours de designer",
                   "ENSCI – Les Ateliers", "23 мин", "Apple Podcasts",
                   "Выпускник ENSCI больше двадцати лет работал с Джаспером Моррисоном. Слушай первые 15 минут. 1. Запиши 2 факта о его учёбе. "
                   "2. Выпиши 3 слова о проектах. 3. По желанию дослушай: он даёт два совета молодым дизайнерам.")],
    links=[["L’École de design: критерии оценки портфолио (PDF)", "https://lecolededesign.com/sites/default/files/medias/file/criteres_d_evaluation_portfolio.pdf"],
           ["Ikonet: графические искусства", IK + "arts-et-architecture/arts-graphiques/"]],
    intro="Две последние недели января: каждый будний день — полная симуляция TCF. Новой грамматики нет. Лексика недели — поступление: портфолио, досье, письмо, "
          "собеседование. Если устала, сделай карточки, лексику и симуляцию, остальное подождёт в очереди.",
    start=True)
DAYS.append(D101)

# ================================================================ 19.01 · урок 10.2 · учёба и досье
D102, W102 = lesson(
    "2027-01-19", 10, "10.2", "sim", "Учёба и досье",
    [("Учёба", [
        V("un cursus", "программа обучения", "Ce cursus dure deux ans.", "Эта программа длится два года."),
        V("une licence", "лиценциат (бакалавр)", "Il faut une licence pour entrer en master.", "Чтобы поступить в магистратуру, нужен диплом бакалавра."),
        V("un master", "магистратура", "Elle prépare un master de design à Lyon.", "Она учится в магистратуре по дизайну в Лионе."),
        V("un diplôme", "диплом", "J’ai obtenu mon diplôme en 2024.", "Я получила диплом в 2024 году."),
        V("une formation", "обучение, образование", "Cette formation est très pratique.", "Это обучение очень практическое."),
        V("un parcours", "путь, биография", "Votre parcours est original.", "У вас необычный путь."),
        V("un enseignant", "преподаватель", "Un enseignant suit chaque projet.", "Каждый проект ведёт преподаватель."),
        V("une matière", "предмет (учебный)", "Ma matière préférée est l’histoire du design.", "Мой любимый предмет — история дизайна."),
    ]), ("Подача досье", [
        V("une candidature", "заявка на поступление", "J’ai envoyé ma candidature hier soir.", "Я отправила заявку вчера вечером."),
        V("un candidat", "кандидат", "Chaque candidat passe devant le jury.", "Каждый кандидат предстаёт перед жюри."),
        V("un dossier de candidature", "пакет документов", "Mon dossier de candidature est presque complet.", "Мой пакет документов почти полный."),
        V("postuler", "подавать заявку", "Je voudrais postuler dans trois écoles.", "Я хотела бы подать заявки в три школы."),
        V("s’inscrire", "записываться, регистрироваться", "On peut s’inscrire en ligne.", "Записаться можно онлайн."),
        V("la date limite", "крайний срок", "La date limite est le 30 janvier.", "Крайний срок — 30 января."),
        V("un justificatif", "подтверждающий документ", "Il manque un justificatif de domicile.", "Не хватает документа об адресе."),
        V("un relevé de notes", "выписка с оценками", "Joignez un relevé de notes traduit.", "Приложите переведённую выписку с оценками."),
        V("une traduction", "перевод", "La traduction du diplôme est obligatoire.", "Перевод диплома обязателен."),
    ]), ("Деньги", [
        V("une bourse", "стипендия", "Elle a demandé une bourse au gouvernement français.", "Она подала на стипендию французского правительства."),
        V("les frais de scolarité", "плата за обучение", "Les frais de scolarité varient selon les écoles.", "Плата за обучение зависит от школы.", g="m"),
        V("le logement", "жильё", "Le logement coûte cher à Paris.", "Жильё в Париже стоит дорого."),
    ]), ("Результат", [
        V("un concours", "конкурсный отбор", "Le concours a lieu en avril.", "Конкурсный отбор проходит в апреле."),
        V("être admis / admise", "быть принятым", "Elle a été admise en deuxième année.", "Её приняли на второй курс.", form="admise"),
        V("un refus", "отказ", "Un refus n’est pas la fin du monde.", "Отказ — не конец света."),
        V("une liste d’attente", "лист ожидания", "Je suis sur une liste d’attente.", "Я в листе ожидания."),
    ])],
    {"title": "Changer de pays pour étudier le design",
     "who": "Рассказ студентки на сайте для иностранных студентов. Написан для урока.",
     "pre": C("« Changer de pays pour étudier le design ». Que va raconter l’auteure ?", ["comment elle est entrée dans une école en France", "ses vacances à Paris", "l’histoire du design", "son premier travail"]),
     "text": "Quand j’ai décidé de faire un master en France, je ne savais pas par où commencer. J’avais une licence de graphisme et trois ans d’expérience. J’ai "
             "d’abord comparé dix écoles : le cursus, les frais de scolarité, la date limite. Puis j’ai préparé mon dossier de candidature. Le plus long, c’était la "
             "traduction de mon diplôme et de mon relevé de notes : il a fallu un mois ! J’ai postulé dans quatre écoles. La première m’a envoyé un refus, la "
             "deuxième m’a mise sur une liste d’attente. J’étais découragée. Mais en mai, j’ai reçu un message : j’étais admise à Saint-Étienne, et j’avais aussi "
             "obtenu une bourse. Mon conseil : commencez tôt, et ne comptez pas sur une seule candidature.",
     "ru": "Когда я решила поступать в магистратуру во Франции, я не знала, с чего начать. У меня был диплом бакалавра по графическому дизайну и три года опыта. "
           "Сначала я сравнила десять школ: программу, плату за обучение, крайний срок. Потом подготовила пакет документов. Дольше всего заняли переводы диплома и "
           "выписки с оценками: на это ушёл месяц! Я подала заявки в четыре школы. Первая прислала отказ, вторая внесла меня в лист ожидания. Я пала духом. Но в "
           "мае я получила сообщение: меня приняли в Сент-Этьен, и ещё я получила стипендию. Мой совет: начинайте заранее и не рассчитывайте на одну заявку.",
     "quiz": [
         Q("Qu’est-ce qui a pris le plus de temps ?", ["les traductions", "le choix des écoles", "le concours", "la recherche d’un logement"]),
         Q("Quelle a été la réponse de la deuxième école ?", ["une liste d’attente", "un refus", "une admission", "aucune réponse"]),
         Q("Quel conseil donne l’auteure ?", ["envoyer plusieurs candidatures", "choisir une seule école", "attendre le mois de mai", "traduire soi-même son diplôme"]),
         VF("Elle avait déjà travaillé avant de postuler.", 0),
         VF("Elle a postulé dans dix écoles.", 1),
         VF("Elle habite dans une résidence universitaire.", 2),
     ],
     "hunt": ["master", "licence", "cursus", "frais", "limite", "candidature", "traduction", "diplôme", "relevé", "postulé", "refus", "attente", "admise", "bourse"],
     "chunks": [["par où commencer", "с чего начать"], ["il a fallu un mois", "понадобился месяц"], ["être découragé", "пасть духом"], ["compter sur", "рассчитывать на"],
                ["obtenir une bourse", "получить стипендию"], ["le plus long, c’était…", "дольше всего было…"]]},
    "учёба и досье",
    prev=W101, pool=W101,
    extra=[
        T("Я подала заявки в четыре школы.", "J’ai postulé dans quatre écoles.", "J’ai envoyé ma candidature à quatre écoles."),
        T("Крайний срок — 30 января.", "La date limite est le 30 janvier.", "La date limite, c’est le 30 janvier."),
        Qt("TCF · Pour payer ses études, elle a demandé une ___ .", ["bourse", "licence", "matière", "traduction"], "Чтобы оплатить учёбу, она подала на стипендию."),
        Qt("TCF · Elle a été ___ dans une école de design à Saint-Étienne.", ["admise", "admis", "admettre", "admettant"], "Её приняли в школу дизайна в Сент-Этьене."),
        Dt("Mon dossier de candidature est presque complet.", "Мой пакет документов почти полный."),
        Ot("Собери: «Плата за обучение зависит от школы»", ["Les frais", "de scolarité", "varient", "selon les écoles"], "Les frais de scolarité varient selon les écoles.",
           "Плата за обучение зависит от школы."),
    ],
    pieces=[P(2, "Твой путь: две фразы — чему и где ты училась, какой у тебя опыт.",
              "J'ai obtenu un diplôme de graphisme en 2022. Depuis trois ans, je travaille comme designer",
              r"\b(diplôme|licence|master|formation|études|étudié|étudie|expérience|travaille|travaillé)\b", "un diplôme / une formation / je travaille depuis…", words=(10, 35))],
    wtext={"intro": "Сегодня в каркас — твой путь (кусок в упражнениях) и первая причина, почему именно эта школа.",
           "micro": [P(4, "Микрозадание: почему эта школа — J’ai choisi votre école parce que… / pour…",
                       "J'ai choisi votre école parce que le cursus est très pratique et que les ateliers sont ouverts à tous",
                       r"\b(votre école|votre formation|votre cursus|votre master)\b", "j’ai choisi votre école parce que… / pour…", words=(8, 30))]},
    wrap={"task": "Доделай недоделанное. Составь вслух список: какие документы есть в твоём досье и чего не хватает (il manque…).",
          "can": ["рассказать об учёбе: une licence, un master, un cursus, un parcours", "назвать документы: un dossier de candidature, un relevé de notes, une traduction",
                  "говорить о сроках и результате: la date limite, être admise, un refus"]},
    tcf=sim(11, *SL),
    listening=[ext(ETABLI % ("aur%C3%A9lien-altius-penser-le-design-en-famille", 1000796644844), "Établi : Aurélien Altius, penser le design en famille",
                   "ENSCI – Les Ateliers", "26 мин", "Apple Podcasts",
                   "Он был парикмахером и вернулся к учёбе после тридцати. Слушай первые 15 минут. 1. Запиши, как он пришёл в дизайн. "
                   "2. Выпиши 3 слова об учёбе. 3. По желанию: скажи вслух, чем его путь похож на твой.")],
    links=[["Ikonet: библиотека", IK + "societe/education/bibliotheque.php"]])
DAYS.append(D102)

# ================================================================ 20.01 · урок 10.3 · мотивационное письмо
D103, W103 = lesson(
    "2027-01-20", 10, "10.3", "sim", "Мотивационное письмо",
    [("Письмо", [
        V("une lettre de motivation", "мотивационное письмо", "Ma lettre de motivation tient sur une page.", "Моё мотивационное письмо занимает одну страницу."),
        V("un destinataire", "адресат", "Vérifie le nom du destinataire avant d’envoyer.", "Проверь имя адресата перед отправкой."),
        V("un courriel", "электронное письмо", "J’ai reçu un courriel de l’école.", "Я получила электронное письмо из школы."),
        V("une pièce jointe", "вложение", "Mon portfolio est en pièce jointe.", "Моё портфолио во вложении."),
        V("un paragraphe", "абзац", "Le premier paragraphe présente le candidat.", "Первый абзац представляет кандидата."),
        V("une formule de politesse", "вежливая концовка письма", "N’oubliez pas la formule de politesse à la fin.", "Не забудьте вежливую концовку."),
        V("cordialement", "с уважением", "Le message se termine par « cordialement ».", "Сообщение заканчивается словом «с уважением»."),
    ]), ("Сильные стороны", [
        V("une compétence", "навык, компетенция", "La modélisation est une compétence utile.", "Моделирование — полезный навык."),
        V("une expérience", "опыт", "J’ai une expérience de trois ans en agence.", "У меня трёхлетний опыт в агентстве."),
        V("un atout", "преимущество, козырь", "Parler trois langues est un atout.", "Говорить на трёх языках — преимущество."),
        V("curieux / curieuse", "любознательный", "Je suis curieuse et j’aime apprendre.", "Я любознательна и люблю учиться.", form="curieuse"),
        V("rigoureux / rigoureuse", "тщательный, строгий", "Ce métier demande un esprit rigoureux.", "Эта профессия требует строгого ума.", form="rigoureux"),
        V("autonome", "самостоятельный", "Les étudiants doivent être autonomes.", "Студенты должны быть самостоятельными.", form="autonomes"),
        V("créatif / créative", "творческий", "Elle est créative et organisée.", "Она творческая и организованная.", form="créative"),
    ]), ("Глаголы письма", [
        V("souhaiter", "желать, хотеть (вежливо)", "Je souhaite rejoindre votre école.", "Я хочу поступить в вашу школу.", form="souhaite"),
        V("rejoindre", "присоединиться", "Elle va rejoindre l’équipe en septembre.", "Она присоединится к команде в сентябре."),
        V("maîtriser", "владеть (навыком)", "Je maîtrise plusieurs logiciels.", "Я владею несколькими программами.", form="maîtrise"),
        V("acquérir", "приобретать (знания)", "Je voudrais acquérir de nouvelles connaissances.", "Я хотела бы приобрести новые знания."),
        V("approfondir", "углублять", "Ce master permet d’approfondir la recherche.", "Эта магистратура позволяет углубить исследование."),
        V("correspondre à", "соответствовать", "Votre programme correspond à mon projet.", "Ваша программа соответствует моему проекту.", form="correspond à"),
        V("convaincre", "убеждать", "Il faut convaincre avec des exemples.", "Убеждать нужно примерами."),
    ]), ("Мотивация", [
        V("la motivation", "мотивация", "La motivation compte autant que le talent.", "Мотивация важна не меньше таланта."),
        V("passionné / passionnée", "увлечённый", "Je suis passionnée par les objets anciens.", "Я увлечена старинными предметами.", form="passionnée"),
        V("une ambition", "стремление, амбиция", "Mon ambition est de créer des objets durables.", "Моё стремление — создавать долговечные вещи."),
        V("un avenir", "будущее", "Je me prépare un avenir dans le design.", "Я готовлю себе будущее в дизайне."),
    ])],
    {"title": "Une lettre qui commence mal",
     "who": "Статья на сайте для студентов: ошибки в письмах и как их исправить. Написана для урока.",
     "pre": C("« Une lettre qui commence mal ». Que va-t-on trouver dans l’article ?", ["des conseils pour écrire une bonne lettre", "une histoire d’amour", "une règle d’orthographe", "une offre d’emploi"]),
     "text": "« Je suis créative et passionnée depuis toujours. » Cette phrase, les écoles la lisent cent fois par jour. Elle ne dit rien de vous. Une bonne lettre de "
             "motivation raconte un fait précis : un objet que vous avez réparé, un projet qui a échoué. Dans le premier paragraphe, dites qui vous êtes et ce que "
             "vous souhaitez. Dans le deuxième, choisissez une expérience et montrez ce que vous avez appris. N’écrivez pas « je suis rigoureuse » : prouvez-le avec "
             "un exemple. Ensuite, expliquez pourquoi le programme correspond à votre projet, sans copier le site de l’école. Terminez par une formule de politesse "
             "simple. Enfin, vérifiez le nom du destinataire : chaque année, des candidats envoient à une école la lettre écrite pour une autre !",
     "ru": "«Я всегда была творческой и увлечённой». Эту фразу школы читают сто раз в день. Она ничего о вас не говорит. Хорошее мотивационное письмо рассказывает "
           "о конкретном факте: о вещи, которую вы починили, о проекте, который не удался. В первом абзаце скажите, кто вы и чего хотите. Во втором выберите один "
           "опыт и покажите, чему вы научились. Не пишите «я тщательная»: докажите это примером. Затем объясните, почему программа соответствует вашему проекту, "
           "не копируя сайт школы. Закончите простой вежливой формулой. И наконец, проверьте имя адресата: каждый год кандидаты отправляют в одну школу письмо, "
           "написанное для другой!",
     "quiz": [
         Q("Que reproche l’article à la première phrase ?", ["elle est banale et ne dit rien de la personne", "elle est trop longue", "elle contient une faute", "elle est trop familière"]),
         Q("Comment montrer une qualité ?", ["avec un exemple", "avec un adjectif", "avec une photo", "avec un diplôme"]),
         Q("Quelle erreur certains candidats font-ils chaque année ?", ["ils envoient la lettre à la mauvaise école", "ils oublient leur nom", "ils écrivent en anglais", "ils n’envoient pas de portfolio"]),
         VF("On peut parler d’un projet qui a échoué.", 0),
         VF("Il est conseillé de copier le site de l’école.", 1),
         VF("La lettre doit être écrite à la main.", 2),
     ],
     "hunt": ["créative", "passionnée", "motivation", "paragraphe", "souhaitez", "expérience", "rigoureuse", "correspond", "politesse", "destinataire"],
     "chunks": [["depuis toujours", "всегда, с самого начала"], ["un fait précis", "конкретный факт"], ["échouer", "потерпеть неудачу"], ["prouver", "доказывать"],
                ["sans copier", "не копируя"], ["terminer par", "заканчивать (чем-то)"]]},
    "мотивационное письмо",
    prev=W102, pool=W102,
    extra=[
        T("Моё портфолио во вложении.", "Mon portfolio est en pièce jointe.", "Vous trouverez mon portfolio en pièce jointe."),
        T("Я хочу поступить в вашу школу.", "Je souhaite rejoindre votre école.", "Je souhaite entrer dans votre école.", "Je voudrais entrer dans votre école."),
        Qt("TCF · Je vous remercie ___ l’attention que vous porterez à ma candidature.", ["de", "à", "par", "en"], "Благодарю вас за внимание, которое вы уделите моей заявке."),
        Qt("TCF · Je ___ comme designer depuis trois ans.", ["travaille", "ai travaillé", "travaillais", "travaillerai"], "Я работаю дизайнером три года."),
        Dt("Votre programme correspond à mon projet professionnel.", "Ваша программа соответствует моему профессиональному проекту."),
        Ot("Собери: «Моё стремление — создавать долговечные вещи»", ["Mon ambition", "est de créer", "des objets", "durables"], "Mon ambition est de créer des objets durables.",
           "Моё стремление — создавать долговечные вещи."),
    ],
    pieces=[P(4, "Мотивация: две фразы — что ты хочешь углубить или освоить и чем программа тебе подходит.",
              "Je souhaite approfondir ma connaissance des matériaux. Votre programme correspond à mon projet",
              r"\b(souhaite|souhaiterais|voudrais|aimerais|correspond|approfondir|acquérir)\b", "je souhaite approfondir… / votre programme correspond à…", words=(10, 35))],
    wtext={"intro": "Сегодня в каркас — мотивация (кусок в упражнениях) и одно качество, доказанное примером.",
           "micro": [P(2, "Микрозадание: докажи качество примером — не «je suis rigoureuse», а что ты сделала: J’ai appris à… / Cette expérience m’a appris à…",
                       "Cette expérience m'a appris à écouter les utilisateurs et à refaire dix fois le même détail",
                       r"\b(appris|réussi|organisé|réalisé|créé|géré|développé)\b", "j’ai appris à… / j’ai réalisé…", words=(8, 30))]},
    wrap={"task": "Доделай недоделанное. Прочитай вслух куски письма, которые уже есть, и найди одну слишком общую фразу. Замени её фактом.",
          "can": ["начать и закончить письмо: un destinataire, une formule de politesse, cordialement", "назвать сильные стороны: une compétence, un atout, maîtriser",
                  "объяснить мотивацию: souhaiter, approfondir, correspondre à"]},
    tcf=sim(11, *CE),
    listening=[ext(ETABLI % ("ga%C3%ABlle-burckl%C3%A9-du-design-textile-%C3%A0-la-contraception", 1000792737147), "Établi : Gaëlle Burcklé, du design textile à la contraception",
                   "ENSCI – Les Ateliers", "18 мин", "Apple Podcasts",
                   "Как дипломный проект стал настоящим делом. 1. Запиши, где она училась и что придумала в дипломе. 2. Выпиши 3 слова об опыте или проекте. "
                   "3. По желанию: перескажи её путь вслух тремя фразами.")],
    links=[["Википедия: Lettre de motivation", WIKI + "Lettre_de_motivation"]])
DAYS.append(D103)

# ================================================================ 21.01 · урок 10.4 · собеседование
D104, W104 = lesson(
    "2027-01-21", 10, "10.4", "sim", "Собеседование с жюри",
    [("Ситуация", [
        V("un entretien", "собеседование", "L’entretien dure vingt minutes.", "Собеседование длится двадцать минут."),
        V("un jury", "жюри, комиссия", "Un jury de quatre personnes écoute les candidats.", "Комиссия из четырёх человек слушает кандидатов."),
        V("une convocation", "приглашение (официальное)", "J’ai reçu une convocation pour le 12 mars.", "Я получила приглашение на 12 марта."),
        V("en visioconférence", "по видеосвязи", "L’oral se passe en visioconférence.", "Устная часть проходит по видеосвязи."),
        V("une connexion", "соединение, связь", "Teste ta connexion la veille.", "Проверь связь накануне."),
        V("le trac", "волнение перед выступлением", "J’ai toujours le trac avant de parler.", "Я всегда волнуюсь перед выступлением."),
    ]), ("Презентация", [
        V("une présentation", "презентация", "Ma présentation commence par une question.", "Моя презентация начинается с вопроса."),
        V("présenter", "представлять", "Vous avez cinq minutes pour présenter un projet.", "У вас пять минут, чтобы представить проект."),
        V("une diapositive", "слайд", "Je montre une diapositive par idée.", "Я показываю по одному слайду на мысль."),
        V("une démarche", "подход, ход работы", "Expliquez votre démarche étape par étape.", "Объясните свой подход шаг за шагом."),
        V("un exemple", "пример", "Donnez un exemple concret.", "Приведите конкретный пример."),
        V("justifier", "обосновывать", "Il faut justifier chaque décision.", "Нужно обосновать каждое решение."),
        V("une décision", "решение (выбор)", "Cette décision a changé tout le projet.", "Это решение изменило весь проект."),
    ]), ("Разговор", [
        V("poser une question", "задать вопрос", "Le jury peut poser une question difficile.", "Жюри может задать трудный вопрос."),
        V("répondre", "отвечать", "Prends ton temps avant de répondre.", "Не торопись с ответом."),
        V("s’exprimer", "выражать мысли, говорить", "Elle sait s’exprimer clairement.", "Она умеет говорить ясно."),
        V("reformuler", "переформулировать", "Pourriez-vous reformuler la question ?", "Не могли бы вы переформулировать вопрос?"),
        V("hésiter", "колебаться, запинаться", "N’hésitez pas à demander des précisions.", "Не стесняйтесь просить уточнений.", form="hésitez"),
        V("un malentendu", "недоразумение", "Une question simple évite un malentendu.", "Простой вопрос помогает избежать недоразумения."),
        V("remercier", "благодарить", "Je tiens à vous remercier pour cet échange.", "Я хочу поблагодарить вас за эту беседу."),
    ]), ("Как держаться", [
        V("la confiance", "уверенность, доверие", "La confiance vient avec la préparation.", "Уверенность приходит с подготовкой."),
        V("à l’aise", "непринуждённо, комфортно", "Je me sens à l’aise en français.", "Я чувствую себя свободно во французском."),
        V("le regard", "взгляд", "Le regard compte autant que les mots.", "Взгляд важен не меньше слов."),
        V("spontané / spontanée", "непосредственный, естественный", "Sa réponse était spontanée et drôle.", "Её ответ был естественным и смешным.", form="spontanée"),
    ])],
    {"title": "« Parlez-nous d’un échec »",
     "who": "Диалог кандидатки с жюри. Написан для урока.",
     "pre": C("Le jury dit : « Parlez-nous d’un échec ». Que veut-il savoir ?", ["comment la candidate réagit aux difficultés", "si elle a de mauvaises notes", "si elle a menti", "combien elle gagne"]),
     "text": "— Bonjour, asseyez-vous. Vous avez cinq minutes pour présenter un projet. — Bonjour, merci. Voici une lampe pliable. Ma démarche a commencé par une "
             "question : pourquoi les lampes de bureau prennent-elles tant de place ? — Pourquoi avoir choisi le papier ? — C’était une décision difficile. Le papier "
             "est fragile, mais il est léger et il donne une lumière douce. — Parlez-nous d’un échec. — Pardon, pourriez-vous reformuler la question ? — Bien sûr : "
             "un moment où rien n’a marché. — Ah, d’accord ! Le premier prototype s’est déchiré devant mes professeurs. J’avais le trac, je ne savais pas quoi "
             "répondre. Ensuite, j’ai testé douze papiers différents. Sans cet échec, je n’aurais pas trouvé le bon. — Merci, c’est un très bon exemple. — Je vous "
             "remercie pour cet entretien.",
     "ru": "— Здравствуйте, садитесь. У вас пять минут, чтобы представить проект. — Здравствуйте, спасибо. Вот складная лампа. Моя работа началась с вопроса: почему "
           "настольные лампы занимают столько места? — Почему вы выбрали бумагу? — Это было трудное решение. Бумага хрупкая, но лёгкая и даёт мягкий свет. "
           "— Расскажите о неудаче. — Простите, не могли бы вы переформулировать вопрос? — Конечно: момент, когда ничего не получилось. — А, понятно! Первый "
           "прототип порвался на глазах у моих преподавателей. Я волновалась и не знала, что ответить. Потом я испытала двенадцать видов бумаги. Без этой неудачи я "
           "не нашла бы нужную. — Спасибо, это очень хороший пример. — Благодарю вас за собеседование.",
     "quiz": [
         Q("Pourquoi la candidate a-t-elle choisi le papier ?", ["il est léger et la lumière est douce", "il est solide", "il est moins cher que le verre", "le jury l’a demandé"]),
         Q("Que fait-elle quand elle ne comprend pas la question ?", ["elle demande de la reformuler", "elle change de sujet", "elle se tait", "elle répond au hasard"]),
         Q("Qu’a-t-elle fait après l’échec du prototype ?", ["elle a testé douze papiers", "elle a abandonné", "elle a choisi le métal", "elle a changé d’école"]),
         VF("La présentation doit durer vingt minutes.", 1),
         VF("Le premier prototype s’est déchiré.", 0),
         VF("La candidate a été admise.", 2),
     ],
     "hunt": ["présenter", "démarche", "question", "décision", "reformuler", "trac", "répondre", "exemple", "remercie", "entretien"],
     "chunks": [["prendre tant de place", "занимать столько места"], ["pourriez-vous…", "не могли бы вы…"], ["rien n’a marché", "ничего не получилось"], ["se déchirer", "порваться"],
                ["je ne savais pas quoi répondre", "я не знала, что ответить"], ["sans cet échec", "без этой неудачи"]]},
    "собеседование",
    prev=W103, pool=W103,
    extra=[
        T("Не могли бы вы переформулировать вопрос?", "Pourriez-vous reformuler la question ?", "Est-ce que vous pourriez reformuler la question ?"),
        T("У меня пять минут, чтобы представить проект.", "J’ai cinq minutes pour présenter un projet.", "J’ai cinq minutes pour présenter mon projet.", "J’ai cinq minutes pour présenter le projet."),
        Qt("TCF · Avant l’oral, elle avait peur : elle avait le ___ .", ["trac", "regard", "jury", "malentendu"], "Перед устной частью ей было страшно: она волновалась."),
        Qt("TCF · Sans cet échec, je n’___ pas trouvé la solution.", ["aurais", "avais", "aurai", "ai"], "Без этой неудачи я не нашла бы решение."),
        Dt("Prenez votre temps avant de répondre au jury.", "Не торопитесь, прежде чем ответить жюри."),
        Ot("Собери: «Уверенность приходит с подготовкой»", ["La confiance", "vient", "avec", "la préparation"], "La confiance vient avec la préparation.", "Уверенность приходит с подготовкой."),
    ],
    pieces=[P(3, "Трудность в проекте: две фразы — какое решение было трудным и чему ты научилась.",
              "Le choix du papier était une décision difficile. Le premier prototype s'est déchiré, mais j'ai compris mon erreur",
              r"\b(décision|difficile|échec|erreur|problème|difficulté|compris|appris)\b", "une décision difficile / une erreur / j’ai compris…", words=(10, 35))],
    wtext={"intro": "Сегодня в каркас — трудность в проекте (кусок в упражнениях) и планы на будущее.",
           "micro": [P(5, "Микрозадание: что ты хочешь делать после учёбы — Après mes études, j’aimerais… / je voudrais…",
                       "Après mes études, j'aimerais ouvrir un petit atelier et créer des objets faciles à réparer",
                       r"\b(aimerais|voudrais|souhaite|souhaiterais|compte|espère)\b", "j’aimerais / je voudrais / j’espère", words=(8, 30))]},
    wrap={"task": "Доделай недоделанное. Поставь таймер на 2 минуты и представь один проект вслух, как перед жюри. Запиши себя на телефон и послушай один раз.",
          "can": ["представить проект: une démarche, un exemple, justifier", "попросить повторить: Pourriez-vous reformuler la question ?",
                  "начать и закончить разговор: présenter, remercier"]},
    tcf=sim(12, *CO),
    listening=[ext("https://podcast.ausha.co/sup-de-pub-podcast/reussir-ton-entretien-posture-regard-et-naturel", "Réussir ton entretien : posture, regard et naturel",
                   "Sup de Pub", "4 мин", "Ausha",
                   "Короткий выпуск с расшифровкой на странице. 1. Послушай без текста и запиши 3 совета. 2. Послушай ещё раз с расшифровкой (Transcription) и проверь себя. "
                   "3. Выпиши 3 слова о позе, взгляде или голосе.")],
    links=[["Onisep: конкурсы в государственные школы искусств", "https://www.onisep.fr/formation/les-principaux-domaines-de-formation/les-ecoles-d-art/ecoles-d-art-publiques-comment-reussir-les-concours-d-entree"]])
DAYS.append(D104)

# ================================================================ 22.01 · урок 10.5 · стажировка и команда
D105, W105 = lesson(
    "2027-01-22", 10, "10.5", "sim", "Стажировка и работа в команде",
    [("Где работают", [
        V("un stage", "стажировка", "Elle fait un stage de six mois.", "Она проходит шестимесячную стажировку."),
        V("un stagiaire", "стажёр", "Un stagiaire participe à tous les projets.", "Стажёр участвует во всех проектах."),
        V("une agence", "агентство", "Il travaille dans une agence de design.", "Он работает в дизайн-агентстве."),
        V("un studio", "студия", "Un petit studio cherche une designer.", "Маленькая студия ищет дизайнера."),
        V("un indépendant", "фрилансер", "Un indépendant trouve lui-même ses clients.", "Фрилансер сам находит себе клиентов."),
        V("un contrat", "договор", "Nous avons signé un contrat d’un an.", "Мы подписали договор на год."),
        V("un salaire", "зарплата", "Le studio propose un salaire correct.", "Студия предлагает нормальную зарплату."),
    ]), ("Люди", [
        V("une équipe", "команда", "C’est une équipe de cinq personnes.", "Это команда из пяти человек."),
        V("un collègue", "коллега", "Un collègue m’a aidée à finir la maquette.", "Коллега помог мне закончить макет."),
        V("un client", "клиент, заказчик", "Un client exigeant fait progresser l’équipe.", "Требовательный заказчик помогает команде расти."),
        V("un chef de projet", "руководитель проекта", "Le chef de projet organise le travail.", "Руководитель проекта организует работу."),
        V("un ingénieur", "инженер", "Un ingénieur vérifie la solidité de la pièce.", "Инженер проверяет прочность детали."),
    ]), ("Организация", [
        V("une réunion", "совещание", "La réunion commence à dix heures.", "Совещание начинается в десять."),
        V("un rendez-vous", "встреча", "J’ai un rendez-vous avec le fabricant.", "У меня встреча с производителем."),
        V("un planning", "график работ", "Le planning change chaque semaine.", "График меняется каждую неделю."),
        V("une échéance", "дедлайн", "L’échéance est fixée au 15 mars.", "Дедлайн назначен на 15 марта."),
        V("une tâche", "задача", "Chaque personne a une tâche précise.", "У каждого своя чёткая задача."),
        V("répartir", "распределять", "On va répartir le travail en trois.", "Мы разделим работу на троих."),
        V("un devis", "смета", "Le client attend un devis pour demain.", "Клиент ждёт смету к завтрашнему дню."),
    ]), ("Сотрудничество", [
        V("collaborer", "сотрудничать", "J’aime collaborer avec des artisans.", "Мне нравится сотрудничать с ремесленниками."),
        V("un retour", "отзыв, обратная связь", "J’attends un retour du client.", "Я жду отзыва от клиента."),
        V("un désaccord", "разногласие", "Un désaccord peut faire avancer le projet.", "Разногласие может продвинуть проект."),
        V("un compromis", "компромисс", "Nous avons trouvé un compromis.", "Мы нашли компромисс."),
        V("être en retard", "опаздывать, отставать", "Le projet est en retard de deux semaines.", "Проект отстаёт на две недели.", form="en retard"),
    ])],
    {"title": "Mon premier stage dans un studio",
     "who": "Запись из блога стажёрки. Написана для урока.",
     "pre": C("« Mon premier stage dans un studio ». Que raconte l’auteure ?", ["sa première expérience professionnelle", "ses études au lycée", "l’achat d’un studio à Paris", "un spectacle"]),
     "text": "Le premier jour, je pensais que je ferais du café. Pas du tout ! Dans ce studio de six personnes, chaque stagiaire reçoit une vraie tâche. La mienne : "
             "préparer les maquettes d’un tabouret pour un client japonais. Tous les lundis, l’équipe se retrouve pour une réunion courte. Le chef de projet présente "
             "le planning et on se répartit le travail. Au début, je n’osais pas demander un retour. Un collègue m’a dit : « Si tu attends la fin, il sera trop "
             "tard. » Il avait raison. Une semaine avant l’échéance, nous avons eu un désaccord avec l’ingénieur : il voulait des pieds plus épais. Nous avons trouvé "
             "un compromis et le tabouret est resté léger. À la fin du stage, le studio m’a proposé un contrat. J’ai dit oui avant même de lire le salaire !",
     "ru": "В первый день я думала, что буду варить кофе. Вовсе нет! В этой студии из шести человек каждый стажёр получает настоящую задачу. Моя: подготовить макеты "
           "табурета для японского клиента. Каждый понедельник команда собирается на короткое совещание. Руководитель проекта показывает график, и мы распределяем "
           "работу. Сначала я не решалась просить обратную связь. Коллега сказал мне: «Если будешь ждать до конца, будет слишком поздно». Он был прав. За неделю до "
           "дедлайна у нас возникло разногласие с инженером: он хотел ножки потолще. Мы нашли компромисс, и табурет остался лёгким. В конце стажировки студия "
           "предложила мне договор. Я сказала «да», даже не прочитав про зарплату!",
     "quiz": [
         Q("Quelle était la tâche de la stagiaire ?", ["préparer les maquettes d’un tabouret", "faire du café", "écrire aux clients", "organiser les réunions"]),
         Q("Que lui a conseillé son collègue ?", ["de demander un retour plus tôt", "de travailler le week-end", "de changer de studio", "de parler moins"]),
         Q("Sur quoi portait le désaccord avec l’ingénieur ?", ["l’épaisseur des pieds", "la couleur du tabouret", "le prix", "le planning"]),
         VF("Le studio compte six personnes.", 0),
         VF("La stagiaire a refusé le contrat.", 1),
         VF("Le tabouret est vendu au Japon depuis un an.", 2),
     ],
     "hunt": ["studio", "stagiaire", "tâche", "client", "équipe", "réunion", "chef", "planning", "retour", "collègue", "échéance", "désaccord", "ingénieur", "compromis",
              "stage", "contrat", "salaire"],
     "chunks": [["pas du tout", "вовсе нет"], ["la mienne", "моя (задача)"], ["je n’osais pas", "я не решалась"], ["il sera trop tard", "будет слишком поздно"],
                ["avoir raison", "быть правым"], ["avant même de", "даже прежде чем"]]},
    "работа в студии",
    prev=W104, pool=W104,
    extra=[
        T("Мы нашли компромисс.", "Nous avons trouvé un compromis.", "On a trouvé un compromis."),
        T("Она проходит стажировку в студии.", "Elle fait un stage dans un studio."),
        Qt("TCF · Il faut finir avant le 15 mars : c’est l’___ .", ["échéance", "équipe", "agence", "ingénieur"], "Нужно закончить до 15 марта: это дедлайн."),
        Qt("TCF · Le tabouret ___ je t’ai parlé est resté léger.", ["dont", "que", "qui", "où"], "Табурет, о котором я тебе говорила, остался лёгким."),
        Dt("Chaque lundi, l’équipe se retrouve pour une réunion.", "Каждый понедельник команда собирается на совещание."),
        Ot("Собери: «Разногласие может продвинуть проект»", ["Un désaccord", "peut", "faire avancer", "le projet"], "Un désaccord peut faire avancer le projet.",
           "Разногласие может продвинуть проект."),
    ],
    pieces=[P(3, "Твоя роль: две фразы — с кем ты работала и за что отвечала.",
              "J'ai travaillé avec un ingénieur et deux graphistes. Ma tâche était de préparer les maquettes",
              r"\b(équipe|collègues?|client|clients|collaboré|avec un|avec une|avec des|avec deux|seule|ma tâche|mon rôle)\b", "en équipe / ma tâche était de… / mon rôle", words=(10, 35))],
    wtext={"intro": "Сегодня в каркас — твоя роль (кусок в упражнениях) и вежливая концовка. Завтра финал: соберёшь письмо целиком.",
           "micro": [P(5, "Микрозадание: поблагодари и закончи письмо — Je vous remercie de… / Je reste à votre disposition…",
                       "Je vous remercie de votre attention et je reste à votre disposition pour un entretien. Cordialement",
                       r"\b(remercie|disposition|cordialement|salutations|merci)\b", "je vous remercie… / cordialement", words=(6, 30))]},
    wrap={"task": "Доделай недоделанное. Завтра финал юнита: перечитай куски письма в шаге «Текст недели».",
          "can": ["рассказать о работе: un stage, une agence, un contrat", "говорить о сроках: un planning, une échéance, être en retard",
                  "говорить о команде: collaborer, un retour, un désaccord, un compromis"]},
    tcf=sim(12, *SL),
    listening=[ext(ETABLI % ("juliette-gelli-faire-beaucoup-avec-peu-sans-renoncer", 1000774327999), "Établi : Juliette Gelli, faire beaucoup avec peu",
                   "ENSCI – Les Ateliers", "26 мин", "Apple Podcasts",
                   "О том, как коллективы и встречи помогают в профессии. Слушай первые 15 минут. 1. Запиши 2 места или человека, важных для её пути. "
                   "2. Выпиши 3 слова о работе в команде. 3. По желанию дослушай фоном.")],
    links=[["Ikonet: офис", IK + "communications-et-bureautique/bureautique/bureau.php"]])
DAYS.append(D105)

# ================================================================ 23.01 · урок 10.6 · финал юнита
DAYS.append(final_day(
    "2027-01-23", 10, "10.6", "Финал юнита: письмо в школу дизайна", "120–150",
    {"title": "Чтение: ENSCI – Les Ateliers", "book": "Википедия", "part": "статья « École nationale supérieure de création industrielle »: вступление",
     "url": WIKI + "%C3%89cole_nationale_sup%C3%A9rieure_de_cr%C3%A9ation_industrielle", "label": "Открыть статью",
     "task": "Парижская школа промышленного дизайна, чей подкаст ты слушала всю неделю. Прочитай вступление. Не переводи каждое слово: ищи даты, людей и "
             "то, чем школа отличается. Потом ответь на вопросы.",
     "gloss": [["un établissement public", "государственное учреждение"], ["placé sous l’autorité de", "подчиняющийся (кому-то)"], ["le parrainage", "покровительство"],
               ["abriter", "размещать у себя"], ["autrefois", "раньше, когда-то"], ["les locaux", "помещения"], ["un horaire", "расписание, часы"],
               ["un classement", "рейтинг"], ["un partenariat", "партнёрство"], ["la pédagogie", "педагогика, методика"]],
     "quiz": [
         C("En quelle année l’école a-t-elle été fondée ?", ["en 1982", "en 1919", "en 1968", "en 2015"]),
         C("Qui a parrainé la création de l’école ?", ["Jean Prouvé et Charlotte Perriand", "Philippe Starck et Le Corbusier", "Walter Gropius et Dieter Rams", "matali crasset et Neri Oxman"]),
         C("Quand les locaux sont-ils ouverts ?", ["24 heures sur 24, 7 jours sur 7", "du lundi au vendredi", "seulement le soir", "de 8 heures à 18 heures"]),
         C("Dans quel arrondissement de Paris se trouve l’école ?", ["le 11e", "le 5e", "le 16e", "le 18e"]),
         C("De quels ministères l’école dépend-elle ?", ["de la Culture et de l’Industrie", "de la Santé et du Travail", "de l’Éducation et du Sport", "des Affaires étrangères"]),
     ]},
    film("Abstract : l’art du design — Cas Holman",
         "Сезон 2, серия про Cas Holman (игрушки и предметы для игры). Лови слова юнита: projet, équipe, processus, exemple, échec — выпиши 5 фраз в поле ниже."),
    {"intro": "Сайт собрал твои куски за неделю в черновик письма. Доведи его до 120–150 слов: кто ты, путь, проект, почему эта школа, планы. "
              "Потом скопируй запрос для Claude, исправь 3 места, которые он отметит, и прочитай письмо вслух.",
     "checklist": ["обращение: Madame, Monsieur, / Mesdames et Messieurs les membres du jury,", "первая фраза: кто ты и зачем пишешь", "путь: depuis … ans, j’ai obtenu…",
                   "один проект и одна трудность", "твоя роль: ma tâche était de…", "почему эта школа — без общих слов", "планы: j’aimerais… / je voudrais…",
                   "концовка: Je vous remercie… Cordialement", "от 120 до 150 слов"]},
    {"task": "Итог юнита. Отметь, что получается. Письмо сохрани отдельно: из него легко сделать версию для каждой школы.",
     "unit": True, "can": ["представить себя и свой проект за 2 минуты"]}))
DAYS.append(sunday("2027-01-24"))
WORDS = W105
