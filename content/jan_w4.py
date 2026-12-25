# -*- coding: utf-8 -*-
"""Январь, неделя 4: юнит 11 « Regard critique » (25–31.01) и финальная симуляция TCF.

Ежедневные симуляции (план «Месяц 4»), лексика — история дизайна, музей, критика, спор о вещах и потреблении.
Факты о стуле № 14 и Juicy Salif — по статьям французской Википедии (проверено 25.12.2026), остальные тексты придуманы для уроков.
Идентификаторы — ключи прогресса: только дописывать в конец.
"""
from jan_common import (V, P, Q, C, VF, T, O, Qt, Ot, Dt, IK, WIKI, SIM, gap, matches, lesson, sim_step, fc, sunday, tr)  # noqa: F401
from jan_w1 import DAYS as D_W1
from jan_w2 import DAYS as D_W2
from jan_w3 import DAYS as D_W3, WORDS as W_PREV, sim, CE

UNIT = {
    "id": 11, "name": "Regard critique",
    "situation": "Говорить о дизайне как критик: рассказать историю предмета, описать выставку, оценить вещь и поспорить о потреблении.",
    "can": [
        "рассказать историю предмета: un courant, une époque, un pionnier",
        "описать выставку: une œuvre, un cartel, la scénographie",
        "оценить предмет и объяснить почему: épuré, réussi, un point faible",
        "представить две точки зрения и свою: d’une part, en revanche, à mon avis",
        "написать аргументированный текст на 120–180 слов — письменное задание 3 формата TCF",
    ],
    "task": "Faut-il encore créer de nouveaux objets ? Document 1 (Léa) : « Nos maisons sont pleines. Un designer devrait réparer et transformer ce qui existe déjà. » "
            "Document 2 (Karim) : « Créer, c’est chercher de meilleures solutions. Sans nouveaux objets, il n’y a pas de progrès. » "
            "Présentez les deux points de vue, puis donnez votre opinion. (120–180 mots)",
    "min": 120, "max": 180, "tcf": 3, "level": "B1+, цель — B2",
    "grammar": "лексика критики и спора, связки (d’une part… d’autre part, en revanche, cependant, donc), уступка (bien que + subjonctif, même si), "
               "мнение (je trouve que, je ne pense pas que + subjonctif), сравнение",
    "parts": [
        {"n": 1, "fr": "Le sujet", "ru": "о чём спор: одна-две фразы"},
        {"n": 2, "fr": "Le point de vue de Léa", "ru": "чинить и переделывать — своими словами"},
        {"n": 3, "fr": "Le point de vue de Karim", "ru": "создавать новое — своими словами"},
        {"n": 4, "fr": "Mon opinion", "ru": "что думаешь ты, с примером предмета"},
        {"n": 5, "fr": "Conclusion", "ru": "вывод одной-двумя фразами"},
    ],
}

DAYS = []

# ================================================================ 25.01 · урок 11.1 · история дизайна
D111, W111 = lesson(
    "2027-01-25", 11, "11.1", "sim", "История дизайна",
    [("Время", [
        V("une époque", "эпоха", "Cette chaise résume toute une époque.", "Этот стул — итог целой эпохи."),
        V("un siècle", "век", "Le magasin existe depuis un siècle.", "Магазин существует уже век."),
        V("une décennie", "десятилетие", "Le plastique domine cette décennie.", "В этом десятилетии господствует пластик."),
        V("contemporain / contemporaine", "современный (нынешний)", "J’aime le design contemporain.", "Я люблю современный дизайн.", form="contemporain"),
        V("ancien / ancienne", "старинный", "Il restaure un meuble ancien.", "Он реставрирует старинную мебель.", form="ancien"),
        V("intemporel / intemporelle", "вне времени", "Cette lampe est intemporelle.", "Эта лампа вне времени.", form="intemporelle"),
        V("démodé / démodée", "вышедший из моды", "Ce canapé est complètement démodé.", "Этот диван совсем вышел из моды.", form="démodé"),
    ]), ("Направления", [
        V("un courant", "направление, течение", "Le Bauhaus est un courant et une école.", "Баухаус — это и направление, и школа."),
        V("un style", "стиль", "Son style est facile à reconnaître.", "Её стиль легко узнать."),
        V("le fonctionnalisme", "функционализм", "Pour le fonctionnalisme, l’usage passe avant la décoration.", "Для функционализма польза важнее украшения."),
        V("un ornement", "украшение, орнамент", "Le meuble n’a aucun ornement.", "На мебели нет ни одного украшения."),
        V("une influence", "влияние", "On voit une influence japonaise.", "Видно японское влияние."),
        V("s’inspirer de", "вдохновляться", "Elle s’inspire de la nature.", "Она вдохновляется природой.", form="s’inspire de"),
    ]), ("Люди и события", [
        V("un pionnier", "первопроходец", "Thonet est un pionnier du meuble industriel.", "Тонет — первопроходец промышленной мебели."),
        V("un créateur", "создатель, автор", "Le nom du créateur est gravé sous le siège.", "Имя автора выгравировано под сиденьем."),
        V("un ébéniste", "мебельщик, краснодеревщик", "Son père était un ébéniste connu.", "Его отец был известным мебельщиком."),
        V("inventer", "изобретать", "Il a inventé une technique pour courber le bois.", "Он изобрёл способ гнуть дерево.", form="inventé"),
        V("une invention", "изобретение", "Cette invention a changé les cuisines.", "Это изобретение изменило кухни."),
        V("un brevet", "патент", "La marque a déposé un brevet.", "Марка оформила патент."),
        V("une commande", "заказ", "Le café a passé une commande de cent chaises.", "Кафе сделало заказ на сто стульев."),
    ]), ("Слава предмета", [
        V("une icône", "икона (стиля)", "Cette chaise est devenue une icône.", "Этот стул стал иконой."),
        V("un éditeur", "производитель дизайнерской мебели", "Un éditeur italien produit cette lampe.", "Эту лампу выпускает итальянская фабрика."),
        V("une réédition", "переиздание", "C’est une réédition d’un modèle de 1950.", "Это переиздание модели 1950 года."),
        V("un exemplaire", "экземпляр", "Il reste un seul exemplaire au musée.", "В музее остался один экземпляр."),
        V("le succès", "успех", "Le succès a été immédiat.", "Успех был мгновенным."),
    ])],
    {"title": "La chaise n° 14, star des bistrots",
     "who": "Статья о стуле, который ты точно видела в кафе. Написана для урока, факты — из французской Википедии.",
     "pre": C("« La chaise n° 14, star des bistrots ». De quoi parle l’article ?", ["d’un meuble célèbre", "d’un restaurant", "d’une actrice", "d’un numéro de rue"]),
     "text": "Vous l’avez vue dans tous les cafés. La chaise n° 14 a été conçue en 1859 par Michael Thonet, un ébéniste devenu industriel. Ce pionnier avait mis au "
             "point un procédé pour courber le bois. Un jour, il reçoit une commande : Anna Daum cherche pour son café des chaises pratiques, élégantes et peu "
             "encombrantes. Le succès est si grand que Thonet décide de produire le modèle en série. En 1930, plus de cinquante millions d’exemplaires avaient déjà été "
             "vendus ! Pour beaucoup d’historiens, c’est la naissance du design d’objet : peu d’ornement, une forme claire et un bon prix. Plus d’un siècle et demi "
             "plus tard, la « chaise bistrot » est toujours au catalogue. Elle n’est pas démodée : elle est devenue une icône.",
     "ru": "Вы видели его во всех кафе. Стул № 14 придумал в 1859 году Михаэль Тонет — мебельщик, ставший промышленником. Этот первопроходец разработал способ "
           "гнуть дерево. Однажды он получает заказ: Анна Даум ищет для своего кафе стулья — практичные, элегантные и не громоздкие. Успех так велик, что Тонет "
           "решает выпускать модель серийно. К 1930 году было продано уже больше пятидесяти миллионов экземпляров! Для многих историков это рождение предметного "
           "дизайна: мало украшений, ясная форма и хорошая цена. Больше полутора веков спустя «стул бистро» по-прежнему в каталоге. Он не вышел из моды: он стал иконой.",
     "quiz": [
         Q("Pourquoi Thonet a-t-il créé cette chaise ?", ["pour répondre à la commande d’un café", "pour gagner un concours", "pour son propre salon", "pour une école"]),
         Q("Quelle technique Thonet maîtrisait-il ?", ["le bois courbé", "le métal soudé", "le plastique moulé", "le verre soufflé"]),
         Q("Combien d’exemplaires avaient été vendus en 1930 ?", ["plus de cinquante millions", "environ cinq mille", "cent mille", "un million"]),
         VF("On ne fabrique plus cette chaise.", 1),
         VF("La chaise a été conçue au XIXe siècle.", 0),
         VF("Anna Daum a acheté cent chaises.", 2),
     ],
     "hunt": ["ébéniste", "pionnier", "commande", "succès", "exemplaires", "ornement", "siècle", "démodée", "icône"],
     "chunks": [["mettre au point", "разработать, довести до ума"], ["un procédé", "способ, технология"], ["si grand que", "такой большой, что"], ["au catalogue", "в каталоге"],
                ["un siècle et demi", "полтора века"], ["devenu industriel", "ставший промышленником"]]},
    "история и слава предмета",
    prev=W_PREV, pool=W_PREV,
    extra=[
        T("Этот стул стал иконой.", "Cette chaise est devenue une icône."),
        T("Она вдохновляется природой.", "Elle s’inspire de la nature."),
        Qt("TCF · La chaise ___ en 1859 par Michael Thonet.", ["a été conçue", "a conçu", "est conçu", "avait conçu"], "Стул был спроектирован в 1859 году Михаэлем Тонетом."),
        Qt("TCF · Un objet ___ ne vieillit pas.", ["intemporel", "démodé", "jetable", "fragile"], "Предмет вне времени не стареет."),
        Dt("Cette invention a changé toute une époque.", "Это изобретение изменило целую эпоху."),
        Ot("Собери: «Её стиль легко узнать»", ["Son style", "est", "facile", "à reconnaître"], "Son style est facile à reconnaître.", "Её стиль легко узнать."),
    ],
    pieces=[P(4, "Предмет-аргумент: две фразы — какая вещь живёт долго и почему она не устарела.",
              "La chaise bistrot existe depuis plus d'un siècle. Elle n'est pas démodée parce que sa forme est simple",
              r"\b(siècle|époque|démodée?|intemporel|intemporelle|icône|depuis|style)\b", "depuis un siècle / intemporel / une icône", words=(10, 35))],
    wtext={"intro": "Последний текст курса — задание 3 TCF, самое трудное: два мнения и твоё, 120–180 слов. Первую часть (два мнения) пиши своими словами, "
                    "не копируй фразы Леа и Карима.",
           "micro": [P(1, "Микрозадание: о чём спор — Aujourd’hui, on se demande si… / La question est de savoir si…",
                       "Aujourd'hui, beaucoup de designers se demandent s'il faut encore créer de nouveaux objets",
                       r"\b(se demande|se demandent|la question|le débat|faut-il)\b", "on se demande si… / la question est de savoir si…", words=(8, 30))]},
    wrap={"task": "Доделай недоделанное. Найди дома самую старую вещь и расскажи вслух её историю: откуда она, какого времени, почему её не выбросили.",
          "can": ["назвать время: une époque, un siècle, une décennie", "говорить о направлениях: un courant, le fonctionnalisme, une influence",
                  "рассказать историю предмета: une commande, un succès, une icône"]},
    tcf=sim(12, *CE),
    listening=[fc("la-piece-jointe/jacques-tati-s-est-il-inspire-d-une-chaise-charlotte-perriand-dans-mon-oncle-2237200",
                  "Jacques Tati s’est-il inspiré d’une chaise Charlotte Perriand dans « Mon Oncle » ?", "La Pièce jointe", "3 мин",
                  "Очень короткий выпуск — слушай 3 раза. 1. О каком фильме и о чьём стуле речь? 2. Запиши 3 слова о мебели. 3. Скажи вслух: ответ автора — да, нет или может быть?")],
    links=[["Википедия: Chaise n° 14", WIKI + "Chaise_no_14"], ["Википедия: Bauhaus", WIKI + "Bauhaus"]],
    intro="Последняя неделя плана. Каждый будний день — симуляция, в пятницу — финальный текст, в субботу — последняя симуляция. Новое только одно: слова, "
          "чтобы спорить о дизайне.",
    start=True)
DAYS.append(D111)

# ================================================================ 26.01 · урок 11.2 · музей и выставка
D112, W112 = lesson(
    "2027-01-26", 11, "11.2", "sim", "Музей и выставка",
    [("В музее", [
        V("un musée", "музей", "Ce musée est fermé le mardi.", "Этот музей закрыт по вторникам."),
        V("une salle", "зал", "La dernière salle est consacrée aux jouets.", "Последний зал посвящён игрушкам."),
        V("une vitrine", "витрина", "Les bijoux sont dans une vitrine.", "Украшения лежат в витрине."),
        V("une collection", "коллекция", "La collection compte mille objets.", "В коллекции тысяча предметов."),
        V("les réserves", "запасники", "La plupart des pièces dorment dans les réserves.", "Большая часть вещей лежит в запасниках.", g="f"),
        V("un visiteur", "посетитель", "Un visiteur sur trois est étranger.", "Каждый третий посетитель — иностранец."),
        V("une visite guidée", "экскурсия", "La visite guidée dure une heure.", "Экскурсия длится час."),
    ]), ("Выставка", [
        V("une exposition", "выставка", "Cette exposition ferme dimanche.", "Эта выставка закрывается в воскресенье."),
        V("une œuvre", "произведение", "Chaque œuvre a son histoire.", "У каждого произведения своя история."),
        V("un commissaire d’exposition", "куратор выставки", "Le commissaire d’exposition choisit les pièces.", "Куратор выбирает экспонаты."),
        V("un vernissage", "вернисаж, открытие", "Le vernissage a lieu jeudi soir.", "Вернисаж состоится в четверг вечером."),
        V("un cartel", "этикетка к экспонату", "Le cartel indique la date et les matériaux.", "На этикетке указаны дата и материалы."),
        V("la scénographie", "оформление экспозиции", "La scénographie guide le regard.", "Оформление экспозиции направляет взгляд."),
        V("l’éclairage", "освещение", "L’éclairage change dans chaque salle.", "Освещение меняется в каждом зале.", g="m"),
        V("une rétrospective", "ретроспектива", "Le musée prépare une rétrospective.", "Музей готовит ретроспективу."),
    ]), ("Билеты", [
        V("un billet", "билет", "J’ai réservé un billet en ligne.", "Я забронировала билет онлайн."),
        V("gratuit / gratuite", "бесплатный", "L’entrée est gratuite le premier dimanche du mois.", "Вход бесплатный в первое воскресенье месяца.", form="gratuite"),
        V("un tarif réduit", "льготный тариф", "Les étudiants ont droit à un tarif réduit.", "Студенты имеют право на льготный билет."),
        V("la file d’attente", "очередь", "La file d’attente était interminable.", "Очередь была бесконечной."),
    ]), ("Глаголы", [
        V("exposer", "выставлять", "Le studio va exposer ses prototypes.", "Студия выставит свои прототипы."),
        V("conserver", "хранить", "Il faut conserver le papier dans le noir.", "Бумагу нужно хранить в темноте."),
        V("prêter", "давать на время", "Une famille a accepté de prêter ce fauteuil.", "Семья согласилась одолжить это кресло."),
        V("découvrir", "открывать для себя", "On peut découvrir des objets oubliés.", "Можно открыть для себя забытые вещи."),
        V("toucher", "трогать", "Il est interdit de toucher les objets.", "Трогать предметы запрещено."),
    ])],
    {"title": "« Défense de ne pas toucher »",
     "who": "Репортаж с выдуманной выставки. Написан для урока.",
     "pre": C("Le titre dit : « Défense de ne pas toucher ». Que doivent faire les visiteurs ?", ["toucher les objets", "rester loin des objets", "acheter les objets", "prendre des photos"]),
     "text": "Dans un musée, on n’a pas le droit de toucher. Ici, c’est le contraire ! Cette exposition présente soixante objets du quotidien, et le visiteur doit les "
             "prendre en main. Dans la première salle, il fait presque noir : l’éclairage est si faible qu’il faut reconnaître une tasse ou une brosse avec les "
             "doigts. Le cartel n’est lisible qu’à la sortie. « On regarde trop et on ne sent pas assez », explique la commissaire. Tous les objets viennent des "
             "réserves ou de particuliers qui ont accepté de les prêter. La scénographie est simple : des tables basses, pas de vitrine. Le soir du vernissage, "
             "la file d’attente faisait le tour du bâtiment. L’entrée est gratuite pour les étudiants. Un conseil : venez tôt et laissez votre sac au vestiaire.",
     "ru": "В музее нельзя трогать. Здесь всё наоборот! Эта выставка показывает шестьдесят повседневных вещей, и посетитель должен брать их в руки. В первом зале "
           "почти темно: освещение такое слабое, что чашку или щётку нужно узнавать пальцами. Этикетку можно прочитать только на выходе. «Мы слишком много смотрим и "
           "недостаточно чувствуем», — объясняет куратор. Все предметы — из запасников или от частных лиц, которые согласились их одолжить. Оформление простое: "
           "низкие столы, никаких витрин. В вечер вернисажа очередь огибала здание. Вход для студентов бесплатный. Совет: приходите пораньше и оставьте сумку в гардеробе.",
     "quiz": [
         Q("Qu’est-ce qui est original dans cette exposition ?", ["on doit toucher les objets", "elle est en plein air", "il n’y a qu’un seul objet", "elle dure un jour"]),
         Q("Pourquoi fait-il presque noir dans la première salle ?", ["pour reconnaître les objets avec les doigts", "à cause d’une panne", "pour protéger le papier", "pour regarder un film"]),
         Q("D’où viennent les objets ?", ["des réserves et de particuliers", "d’un magasin", "d’une usine", "d’un autre pays"]),
         VF("Les étudiants entrent sans payer.", 0),
         VF("Les objets sont protégés par des vitrines.", 1),
         VF("L’exposition va voyager à l’étranger.", 2),
     ],
     "hunt": ["musée", "toucher", "exposition", "visiteur", "salle", "éclairage", "cartel", "commissaire", "réserves", "prêter", "scénographie", "vitrine", "vernissage", "file", "gratuite"],
     "chunks": [["avoir le droit de", "иметь право"], ["c’est le contraire", "всё наоборот"], ["prendre en main", "взять в руки"], ["un particulier", "частное лицо"],
                ["faire le tour de", "огибать, обходить вокруг"], ["le vestiaire", "гардероб"]]},
    "музей и выставка",
    prev=W111, pool=W111,
    extra=[
        T("Вход бесплатный для студентов.", "L’entrée est gratuite pour les étudiants."),
        T("Трогать предметы запрещено.", "Il est interdit de toucher les objets."),
        Qt("TCF · Le nom de l’artiste est écrit sur le ___ .", ["cartel", "billet", "visiteur", "vernissage"], "Имя художника написано на этикетке."),
        Qt("TCF · Bien que l’exposition ___ petite, elle est passionnante.", ["soit", "est", "sera", "serait"], "Хотя выставка небольшая, она очень увлекательная."),
        Dt("La commissaire a choisi soixante objets du quotidien.", "Куратор выбрала шестьдесят повседневных вещей."),
        Ot("Собери: «Оформление экспозиции направляет взгляд»", ["La scénographie", "guide", "le", "regard"], "La scénographie guide le regard.", "Оформление экспозиции направляет взгляд."),
    ],
    pieces=[P(2, "Мнение Леа своими словами: две фразы — что она предлагает и почему. Selon Léa… / Elle pense que…",
              "Selon Léa, nous avons déjà trop de choses chez nous. Elle pense qu'il vaut mieux réparer les objets existants",
              r"\b(selon léa|léa pense|léa trouve|pour léa|d'après léa|elle pense|elle trouve|d'une part)\b", "selon Léa… / elle pense que…", words=(10, 35))],
    wtext={"intro": "Сегодня в каркас — мнение Леа (кусок в упражнениях) и довод в его пользу.",
           "micro": [P(2, "Микрозадание: один факт или пример в поддержку Леа — Par exemple… / En effet…",
                       "En effet, beaucoup de meubles anciens sont encore solides et peuvent servir longtemps",
                       r"\b(par exemple|en effet|de plus|car|parce que|parce qu')", "par exemple / en effet / de plus", words=(8, 30))]},
    wrap={"task": "Доделай недоделанное. Опиши вслух последнюю выставку, где ты была: что показывали, какое было освещение, что понравилось.",
          "can": ["сориентироваться в музее: une salle, un billet, un tarif réduit", "описать выставку: une œuvre, un cartel, la scénographie",
                  "пересказать чужое мнение: selon Léa, elle pense que"]},
    tcf=sim_step(),
    listening=[fc("a-voix-nue/charlotte-perriand-on-ne-peut-pas-creer-si-on-ne-connait-pas-l-usage-3864436",
                  "Charlotte Perriand : « On ne peut pas créer si on ne connaît pas l’usage »", "À voix nue", "24 мин",
                  "Голос самой Шарлотты Перриан, о которой ты читала 9 января. Слушай первые 12–15 минут. 1. Как ты понимаешь название выпуска? Запиши одной фразой. "
                  "2. Выпиши 3 слова о проекте или использовании. 3. По желанию дослушай фоном.")],
    links=[["Ikonet: музей", IK + "arts-et-architecture/beaux-arts/musee.php"]])
DAYS.append(D112)

# ================================================================ 27.01 · урок 11.3 · оценить предмет
D113, W113 = lesson(
    "2027-01-27", 11, "11.3", "sim", "Оценить предмет",
    [("Хорошо", [
        V("élégant / élégante", "элегантный", "Le pied de la lampe est fin et élégant.", "Ножка лампы тонкая и элегантная.", form="élégant"),
        V("épuré / épurée", "лаконичный, очищенный", "Elle dessine des formes épurées.", "Она рисует лаконичные формы.", form="épurées"),
        V("sobre", "сдержанный", "Le packaging est sobre et clair.", "Упаковка сдержанная и понятная."),
        V("ingénieux / ingénieuse", "остроумный, хитроумный", "Le système de fermeture est ingénieux.", "Система закрывания остроумная.", form="ingénieux"),
        V("original / originale", "оригинальный", "L’idée est originale, mais difficile à réaliser.", "Идея оригинальная, но трудная в исполнении.", form="originale"),
        V("réussi / réussie", "удачный", "C’est un objet vraiment réussi.", "Это действительно удачный предмет.", form="réussi"),
        V("harmonieux / harmonieuse", "гармоничный", "Les proportions sont harmonieuses.", "Пропорции гармоничные.", form="harmonieuses"),
    ]), ("Плохо", [
        V("laid / laide", "некрасивый", "Je trouve ce fauteuil franchement laid.", "Я считаю это кресло откровенно некрасивым.", form="laid"),
        V("banal / banale", "заурядный", "Le résultat est un peu banal.", "Результат немного заурядный.", form="banal"),
        V("inutile", "бесполезный", "Ce bouton est inutile.", "Эта кнопка бесполезна."),
        V("raté / ratée", "неудачный", "La poignée est ratée : on se brûle les doigts.", "Ручка неудачная: обжигаешь пальцы.", form="ratée"),
        V("un gadget", "безделушка", "Pour moi, c’est un gadget, pas un outil.", "По мне, это безделушка, а не инструмент."),
        V("un défaut", "недостаток", "Son seul défaut, c’est le poids.", "Его единственный недостаток — вес."),
    ]), ("Анализ", [
        V("une critique", "критика, рецензия", "J’ai lu une critique très sévère.", "Я прочитала очень суровую рецензию."),
        V("un point fort", "сильная сторона", "La simplicité est son point fort.", "Простота — его сильная сторона."),
        V("un point faible", "слабая сторона", "Le prix reste le point faible du projet.", "Цена остаётся слабым местом проекта."),
        V("la fonction", "функция", "Ici, la forme suit la fonction.", "Здесь форма следует функции."),
        V("un détail", "деталь, мелочь", "Chaque détail est pensé.", "Каждая деталь продумана."),
        V("l’équilibre", "равновесие", "L’objet trouve un équilibre entre beauté et usage.", "Предмет находит равновесие между красотой и пользой.", g="m"),
        V("l’esthétique", "эстетика", "L’esthétique ne suffit pas.", "Одной эстетики мало.", g="f"),
    ]), ("Реакция", [
        V("apprécier", "ценить", "Les cuisiniers vont apprécier ce couteau.", "Повара оценят этот нож."),
        V("séduire", "покорять, привлекать", "La couleur peut séduire les jeunes.", "Цвет может привлечь молодёжь."),
        V("décevoir", "разочаровывать", "Le produit final m’a déçue.", "Готовый продукт меня разочаровал.", form="déçue"),
        V("reprocher", "упрекать, ставить в вину", "On peut reprocher à la chaise son manque de confort.", "Стул можно упрекнуть в неудобстве."),
    ])],
    {"title": "Le presse-agrume le plus célèbre du monde",
     "who": "Критическая заметка о Juicy Salif. Написана для урока, факты — из французской Википедии.",
     "pre": C("On présente ici un presse-agrume. À quoi sert cet objet ?", ["à faire du jus de citron ou d’orange", "à couper le pain", "à chauffer l’eau", "à ouvrir une bouteille"]),
     "text": "Trois longs pieds, un corps en aluminium : le Juicy Salif ressemble à un calamar ou à une fusée. Philippe Starck l’a imaginé pour la marque italienne "
             "Alessi, qui le vend depuis 1990. Plus de deux millions d’exemplaires ont trouvé leur place dans les cuisines. Son point fort, c’est sa silhouette : "
             "élégante, originale, impossible à oublier. Mais remplit-il sa fonction ? Pas vraiment. Les pépins tombent dans le verre et l’objet n’est pas très "
             "stable. Un défaut grave ? Pour Starck, l’objet devait surtout lancer la conversation. Certains y voient un gadget inutile, d’autres une sculpture. À "
             "mon avis, c’est un objet réussi, mais un presse-agrume raté. Il montre bien que l’esthétique et l’usage ne trouvent pas toujours leur équilibre.",
     "ru": "Три длинные ножки, алюминиевый корпус: Juicy Salif похож на кальмара или на ракету. Филипп Старк придумал его для итальянской марки Alessi, которая "
           "продаёт его с 1990 года. Больше двух миллионов экземпляров нашли место на кухнях. Его сильная сторона — силуэт: элегантный, оригинальный, "
           "незабываемый. Но выполняет ли он свою функцию? Не совсем. Косточки падают в стакан, а сам предмет не очень устойчив. Серьёзный недостаток? Для Старка "
           "предмет должен был прежде всего завязывать разговор. Одни видят в нём бесполезную безделушку, другие — скульптуру. По-моему, это удачный предмет, но "
           "неудачная соковыжималка. Он хорошо показывает, что эстетика и польза не всегда находят равновесие.",
     "quiz": [
         Q("Quel est le principal point fort de l’objet ?", ["sa silhouette", "sa stabilité", "son prix", "son poids"]),
         Q("Quel problème pratique est mentionné ?", ["les pépins tombent dans le verre", "l’objet rouille", "il est trop lourd", "il se casse facilement"]),
         Q("Quelle est l’opinion de l’auteur ?", ["l’objet est réussi, mais il presse mal", "l’objet est laid et inutile", "c’est le meilleur presse-agrume", "il faut arrêter de le vendre"]),
         VF("Le Juicy Salif est vendu depuis 1990.", 0),
         VF("Pour Starck, l’essentiel était l’efficacité.", 1),
         VF("L’auteur possède un Juicy Salif.", 2),
     ],
     "hunt": ["fort", "élégante", "originale", "fonction", "défaut", "gadget", "inutile", "réussi", "raté", "esthétique", "équilibre"],
     "chunks": [["ressembler à", "быть похожим на"], ["remplir sa fonction", "выполнять свою функцию"], ["un pépin", "косточка (в цитрусе)"], ["lancer la conversation", "завязать разговор"],
                ["certains…, d’autres…", "одни…, другие…"], ["impossible à oublier", "незабываемый"]]},
    "оценка предмета",
    prev=W112, pool=W112,
    extra=[
        T("Это удачный предмет.", "C’est un objet réussi."),
        T("Его единственный недостаток — цена.", "Son seul défaut, c’est le prix.", "Son seul défaut est le prix.", "Son seul défaut, c’est son prix.", "Son seul défaut est son prix."),
        Qt("TCF · Je ne pense pas que cet objet ___ pratique.", ["soit", "est", "sera", "était"], "Я не думаю, что этот предмет практичный."),
        Qt("TCF · L’objet est très beau ; ___ , il ne sert à rien.", ["en revanche", "grâce à", "afin que", "puisque"], "Предмет очень красивый, зато он ни на что не годен."),
        Dt("La simplicité est le point fort de ce projet.", "Простота — сильная сторона этого проекта."),
        Ot("Собери: «Здесь форма следует функции»", ["Ici,", "la forme", "suit", "la fonction"], "Ici, la forme suit la fonction.", "Здесь форма следует функции."),
    ],
    pieces=[P(3, "Мнение Карима своими словами: две фразы, начни со связки контраста. En revanche, Karim… / Karim, au contraire…",
              "En revanche, Karim trouve que la création est nécessaire. Pour lui, un nouvel objet peut être une meilleure solution",
              r"\b(en revanche|au contraire|karim|pour lui|d'autre part|par contre|cependant)\b", "en revanche, Karim… / pour lui…", words=(10, 35))],
    wtext={"intro": "Сегодня в каркас — мнение Карима (кусок в упражнениях) и пример в его пользу.",
           "micro": [P(3, "Микрозадание: пример нового предмета, который действительно помог людям — Par exemple… / Grâce à…",
                       "Par exemple, grâce à l'impression 3D, on fabrique des prothèses moins chères",
                       r"\b(par exemple|grâce à|grâce au|grâce aux|permet|permettent|aide|aident)\b", "par exemple / grâce à… / permet de…", words=(8, 30))]},
    wrap={"task": "Доделай недоделанное. Выбери любую вещь на столе и дай рецензию вслух: сильная сторона, слабая сторона, вывод.",
          "can": ["похвалить предмет: élégant, épuré, ingénieux, réussi", "покритиковать: un défaut, un point faible, inutile, raté",
                  "противопоставить: en revanche, cependant, certains…, d’autres…"]},
    tcf=sim_step(),
    listening=[fc("le-billet-culturel/charlotte-perriand-une-cote-contre-nature-4790700", "Charlotte Perriand, une cote contre nature ?", "Le Billet culturel", "4 мин",
                  "О ценах на мебель Перриан на аукционах. 1. Послушай без пауз: автор хвалит или критикует? 2. Послушай ещё раз и запиши 2 довода. 3. Выпиши 3 слова о цене или продаже."),
               fc("comme-personne/elle-a-relooke-les-billets-en-euro-la-designeuse-isabelle-daeron-4310662", "Elle a relooké les billets en euro : Isabelle Daëron", "Comme personne", "4 мин",
                  "Дизайнер, которая предложила новые банкноты евро. На странице есть статья к выпуску. 1. Что нарисовано на банкнотах? Запиши 3 слова. 2. Проверь себя по статье.")],
    links=[["Википедия: Juicy Salif", WIKI + "Juicy_Salif"], ["Ikonet: предметы быта", IK + "maison/ameublement-de-la-maison/articles-menagers.php"]])
DAYS.append(D113)

# ================================================================ 28.01 · урок 11.4 · спор о вещах
D114, W114 = lesson(
    "2027-01-28", 11, "11.4", "sim", "Спор: вещи и потребление",
    [("Потребление", [
        V("la consommation", "потребление", "La consommation augmente avant Noël.", "Перед Рождеством потребление растёт."),
        V("la surconsommation", "сверхпотребление", "La surconsommation épuise la planète.", "Сверхпотребление истощает планету."),
        V("un consommateur", "потребитель", "Le consommateur compare les prix.", "Потребитель сравнивает цены."),
        V("un achat", "покупка", "Un achat sur deux se fait en ligne.", "Каждая вторая покупка совершается онлайн."),
        V("la publicité", "реклама", "La publicité crée de nouveaux désirs.", "Реклама создаёт новые желания."),
        V("une marque", "бренд, марка", "Cette marque promet dix ans de garantie.", "Этот бренд обещает десять лет гарантии."),
        V("abordable", "доступный по цене", "Un bon meuble devrait rester abordable.", "Хорошая мебель должна оставаться доступной по цене."),
        V("jetable", "одноразовый", "Le rasoir jetable date de 1975.", "Одноразовая бритва появилась в 1975 году."),
    ]), ("Спор", [
        V("un débat", "спор, дискуссия", "Le débat divise les designers.", "Этот спор разделяет дизайнеров."),
        V("un enjeu", "важный вопрос, ставка", "Le climat est un enjeu majeur.", "Климат — вопрос первостепенной важности."),
        V("un point de vue", "точка зрения", "Je comprends ton point de vue.", "Я понимаю твою точку зрения."),
        V("un argument", "аргумент", "Voilà un argument solide.", "Вот веский аргумент."),
        V("une responsabilité", "ответственность", "Le designer a une responsabilité envers la société.", "У дизайнера есть ответственность перед обществом."),
        V("le progrès", "прогресс", "Le progrès ne règle pas tout.", "Прогресс решает не всё."),
        V("l’intelligence artificielle", "искусственный интеллект", "L’intelligence artificielle dessine des chaises en une seconde.", "Искусственный интеллект рисует стулья за секунду.", g="f"),
    ]), ("Глаголы спора", [
        V("soutenir", "поддерживать, утверждать", "Je veux soutenir cette idée.", "Я хочу поддержать эту идею."),
        V("s’opposer à", "выступать против", "Des associations s’opposent à ce projet.", "Общественные организации выступают против этого проекта.", form="s’opposent à"),
        V("éviter", "избегать", "On peut éviter beaucoup de déchets.", "Можно избежать большого количества отходов."),
        V("réduire", "сокращать", "Il faut réduire les emballages.", "Нужно сократить упаковку."),
        V("interdire", "запрещать", "Faut-il interdire les objets à usage unique ?", "Нужно ли запретить одноразовые вещи?"),
        V("encourager", "поощрять", "La loi doit encourager la réparation.", "Закон должен поощрять ремонт."),
        V("transformer", "переделывать, превращать", "On peut transformer une porte en table.", "Дверь можно превратить в стол."),
    ]), ("Связки", [
        V("d’une part", "с одной стороны", "Il y a d’une part le prix, d’autre part la qualité.", "С одной стороны цена, с другой — качество."),
        V("cependant", "однако", "Le projet est beau ; cependant, il coûte cher.", "Проект красивый, однако он дорогой."),
        V("en conclusion", "в заключение", "En conclusion, les deux idées se complètent.", "В заключение: обе идеи дополняют друг друга."),
    ])],
    {"title": "Forum : « Avons-nous besoin d’une chaise de plus ? »",
     "who": "Спор на форуме о дизайне. Написан для урока — это образец того, как излагать два мнения.",
     "pre": C("Un forum pose la question : « Avons-nous besoin d’une chaise de plus ? ». Quel est le vrai sujet ?", ["la création et la consommation", "le prix du bois", "le mal de dos", "la taille des appartements"]),
     "text": "INÈS : Il existe déjà des milliers de modèles de chaises. Pourquoi en dessiner une de plus ? La publicité nous pousse à l’achat, et la moitié des meubles finit à "
             "la décharge. Notre responsabilité, c’est de réduire la surconsommation. Je préfère transformer une vieille porte en table. HUGO : Je comprends ton point de "
             "vue, cependant je ne suis pas d’accord. Il y a d’une part les objets inutiles, d’autre part ceux qui améliorent la vie. Une chaise légère et abordable "
             "peut aider un hôpital ou une école. Si l’on interdit la nouveauté, on arrête le progrès. INÈS : Ton argument est bon, mais combien de nouvelles chaises "
             "sont vraiment meilleures ? HUGO : Une sur cent, peut-être. C’est pour celle-là que je travaille. INÈS : Alors dessine-la, mais fais en sorte qu’on puisse "
             "la réparer !",
     "ru": "ИНЕС: Моделей стульев и так тысячи. Зачем рисовать ещё один? Реклама подталкивает нас к покупке, а половина мебели оказывается на свалке. Наша "
           "ответственность — сократить сверхпотребление. Мне больше нравится превратить старую дверь в стол. ЮГО: Я понимаю твою точку зрения, однако я не "
           "согласен. Есть, с одной стороны, бесполезные вещи, а с другой — те, что улучшают жизнь. Лёгкий и недорогой стул может помочь больнице или школе. Если "
           "запретить новое, прогресс остановится. ИНЕС: Хороший аргумент, но сколько новых стульев действительно лучше? ЮГО: Может быть, один из ста. Ради него я "
           "и работаю. ИНЕС: Тогда нарисуй его, но сделай так, чтобы его можно было починить!",
     "quiz": [
         Q("Que reproche Inès aux nouveaux meubles ?", ["ils encouragent la surconsommation", "ils sont trop lourds", "ils sont laids", "ils sont mal vendus"]),
         Q("Dans quel cas une nouvelle chaise est-elle utile, selon Hugo ?", ["quand elle améliore la vie des gens", "quand elle est chère", "quand elle est à la mode", "quand elle est en bois"]),
         Q("Que demande Inès à la fin ?", ["une chaise réparable", "une chaise gratuite", "une table", "une publicité"]),
         VF("Hugo pense que toutes les nouvelles chaises sont meilleures.", 1),
         VF("Inès aime donner une nouvelle vie aux vieux objets.", 0),
         VF("Hugo travaille dans un hôpital.", 2),
     ],
     "hunt": ["publicité", "achat", "responsabilité", "réduire", "surconsommation", "transformer", "point", "cependant", "abordable", "interdit", "progrès", "argument"],
     "chunks": [["pousser à", "подталкивать к"], ["finir à la décharge", "оказаться на свалке"], ["je ne suis pas d’accord", "я не согласен"], ["une sur cent", "одна из ста"],
                ["faire en sorte que", "сделать так, чтобы"], ["combien de … sont vraiment…", "сколько … действительно…"]]},
    "спор о потреблении",
    prev=W113, pool=W113,
    extra=[
        T("Я понимаю твою точку зрения, однако я не согласна.", "Je comprends ton point de vue, cependant je ne suis pas d’accord.",
          "Je comprends ton point de vue ; cependant, je ne suis pas d’accord.", "Je comprends ton point de vue, mais je ne suis pas d’accord."),
        T("Нужно сократить упаковку.", "Il faut réduire les emballages.", "Il faut réduire l’emballage."),
        Qt("TCF · Il faut que les marques ___ des objets réparables.", ["fassent", "font", "feront", "faisaient"], "Нужно, чтобы бренды делали ремонтопригодные вещи."),
        Qt("TCF · Ce meuble n’est pas cher : il est ___ .", ["abordable", "jetable", "raté", "ancien"], "Эта мебель недорогая: она доступна по цене."),
        Dt("Le designer a une responsabilité envers la société.", "У дизайнера есть ответственность перед обществом."),
        Ot("Собери: «Дверь можно превратить в стол»", ["On peut", "transformer", "une porte", "en table"], "On peut transformer une porte en table.", "Дверь можно превратить в стол."),
    ],
    pieces=[P(4, "Твоё мнение: две фразы — с кем ты согласна и почему. À mon avis… / Je pense que… / Je suis d’accord avec…",
              "À mon avis, les deux ont raison. Je pense qu'il faut créer moins, mais mieux",
              r"(à mon avis|je pense|je trouve|je crois|selon moi|pour moi|je suis d'accord|je ne suis pas d'accord)", "à mon avis / je pense que / selon moi", words=(10, 35))],
    wtext={"intro": "Сегодня в каркас — твоё мнение (кусок в упражнениях) и вывод. Завтра соберёшь текст целиком.",
           "micro": [P(5, "Микрозадание: вывод одной-двумя фразами — En conclusion… / Pour conclure… / Finalement…",
                       "En conclusion, un bon designer sait créer, mais il sait aussi dire non",
                       r"\b(en conclusion|pour conclure|finalement|en résumé|bref|donc)\b", "en conclusion / pour conclure / finalement", words=(8, 30))]},
    wrap={"task": "Доделай недоделанное. Поспорь сама с собой вслух: минуту защищай Инес, минуту — Юго.",
          "can": ["говорить о потреблении: un achat, la publicité, abordable, jetable", "спорить: un argument, un point de vue, soutenir, s’opposer à",
                  "связывать мысли: d’une part, cependant, en conclusion"]},
    tcf=sim_step(),
    listening=[fc("a-voix-nue/et-si-le-design-etait-politique-3342466", "matali crasset : « Et si le design était politique ? »", "À voix nue", "28 мин",
                  "Последний выпуск серии, которую ты слушала в январе. Слушай первые 15 минут. 1. Почему дизайн может быть политикой? Запиши одну мысль. "
                  "2. Выпиши 3 слова урока. 3. По желанию: согласна ли ты? Скажи вслух две фразы.")],
    links=[["Википедия: Surconsommation", WIKI + "Surconsommation"]])
DAYS.append(D114)

# ================================================================ 29.01 · урок 11.5 · финал юнита и повторение месяца
MONTH = [d["vocab"] for d in D_W1 + D_W2 + D_W3 + DAYS if d.get("vocab")]
# По одному слову из каждого урока января (третье с конца): вспомнить по-русски, вписать по-французски.
MIX = [g for g in (gap(ws[-3]) for ws in MONTH) if g]
DAYS.append({
    "date": "2027-01-29", "type": "финал", "unit": 11, "lesson": "11.5", "minutes": 210,
    "topic": "Финал юнита: два мнения и твоё",
    "intro": "Последний учебный день плана: симуляция, слова всего января и финальный текст. Завтра только симуляция, ничего нового.",
    "steps": [
        {"kind": "review", "title": "Карточки", "min": 15},
        sim_step(),
        {"kind": "exercises", "title": "Слова всего января", "min": 35},
        {"kind": "wtext", "title": "Текст недели: довести до 120–180 слов", "min": 45, "final": True},
        {"kind": "wrap", "title": "Faites le point", "min": 15},
    ],
    "exercises": MIX + [
        matches([ws[4] for ws in MONTH[0:5]]), matches([ws[4] for ws in MONTH[5:10]]), matches([ws[4] for ws in MONTH[10:15]]),
        T("Стол из дуба, а ножки из стали.", "La table est en chêne et les pieds sont en acier.", "La table est en chêne, et les pieds sont en acier.",
          "La table est en chêne mais les pieds sont en acier."),
        T("Клиент утвердил прототип.", "Le client a validé le prototype."),
        T("Моё портфолио во вложении.", "Mon portfolio est en pièce jointe.", "Vous trouverez mon portfolio en pièce jointe."),
        Dt("Un bon objet trouve un équilibre entre la forme et la fonction.", "Хороший предмет находит равновесие между формой и функцией."),
    ],
    "wtext": {"intro": "Сайт собрал твои куски в черновик. Доведи текст до 120–180 слов: тема, мнение Леа, мнение Карима, твоё мнение, вывод. Потом скопируй запрос для "
                       "Claude, исправь 3 места, которые он отметит, и прочитай текст вслух.",
              "checklist": ["тема: on se demande si…", "мнение Леа своими словами: selon Léa…", "мнение Карима со связкой: en revanche, Karim…",
                            "два мнения — примерно треть текста, твоё — две трети", "твоё мнение и пример предмета: à mon avis…",
                            "одна уступка: bien que + subjonctif или même si", "минимум 4 связки: d’une part, cependant, donc, en conclusion",
                            "фразы из документов не скопированы", "от 120 до 180 слов"]},
    "wrap": {"task": "Итог юнита и месяца. Перечитай журнал ошибок симуляций и выбери 3 ошибки, которые повторялись чаще всего. Скажи вслух правильный вариант каждой.",
             "unit": True, "can": ["описать, оценить и защитить предмет по-французски без подготовки"]},
})

# ================================================================ 30.01 · урок 11.6 · финальная симуляция
_fin = sim_step(100)
_fin["title"] = "Финальная симуляция TCF"
_fin["task"] = ("90 минут в реальных условиях: без словаря, без пауз, телефон в другой комнате. Потом 10 минут: запиши результат и сравни с прошлыми — "
                "сайт покажет их ниже. Больше сегодня ничего не учи: на экзамен идут с ясной головой.")
DAYS.append({
    "date": "2027-01-30", "type": "контроль", "unit": 11, "lesson": "11.6", "minutes": 100,
    "topic": "Финальная симуляция TCF",
    "intro": "Финиш плана: четыре месяца от первых слов до симуляций TCF. Сегодня только 90 минут теста и сравнение с результатами осени.",
    "steps": [_fin],
})
DAYS.append(sunday("2027-01-31"))
