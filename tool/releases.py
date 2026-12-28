"""What's new: every version of Taskward, the newest first, in both languages — from the
What's New each one went to the App Store with (App Store Connect, en-US and ru).

A version: its number; when it came out — a day, a month, or None while it is on review, not
written on the page, only for which version is the latest out; its
platforms; a line of what it is about; its two or three changes that matter, each with a mark
from the icons' sprite and a colour, as the app marks its lists; and the rest, each labelled
new, better or fixed. 'mac' marks what is the Mac's alone, 'pro' what is Pro's.

A change may end on its pictures: pieces of the app's screen (`shots`, each a name and what it
is called under it, or None), cut out by the app's tool/shots/site_news_test.dart and laid in by
`python3 tool/assets.py news`; `narrow` for one standing up, shown at a phone's width; `stack` for wide ones, one under
another and not side by side.
"""

# Mark colours, the lists' own in the app (list_hint's markers).
BLUE, RED, GREEN, ORANGE, VIOLET, YELLOW = '#4AA8F0', '#FF6B5E', '#3FB27F', '#FFA23A', '#7E68CF', '#E7B92F'
PINK = '#F06FB3'

RELEASES = [
    {
        'v': '1.0.13', 'when': None, 'on': ['ipad', 'iphone', 'mac'],
        'line': {'en': 'Taskward comes to iPad: your lists beside your day, in a window of any size. And ready-made lists on every device.', 'ru': 'Taskward теперь на iPad: списки рядом с вашим днём, в окне любого размера. И готовые списки на всех устройствах.'},
        'changes': [
            ('list', BLUE, [],
             {'en': ('Taskward on iPad', 'Lists, projects and the calendar in a sidebar, the open card beside them, upright or on its side. Your tasks arrive from your iPhone and Mac over iCloud.'), 'ru': ('Taskward на iPad', 'Списки, проекты и календарь в боковой панели, рядом открытая карточка, в любом положении экрана. Задачи с iPhone и Mac приходят через iCloud.')},
             {'shots': [('ipad_side', None)]}),
            ('drag', GREEN, [],
             {'en': ('In any window', 'Put Taskward beside another app, or draw its window as small as a phone: the sidebar gives way to cards. What you’re writing stays as the window changes.'), 'ru': ('В окне любого размера', 'Поставьте Taskward рядом с другим приложением или уменьшите окно до размера телефона: вместо боковой панели появятся карточки. То, что вы пишете, при этом остаётся на месте.')},
             {'shots': [('ipad_narrow', None)], 'narrow': True}),
            ('cardFile', ORANGE, [],
             {'en': ('Or cards in a holder', 'Prefer the wooden holder from your iPhone? Pick it in Settings, Appearance, Window, and it stays at any size.'), 'ru': ('Или карточки в держателе', 'Больше нравится деревянный держатель, как на iPhone? Выберите его в «Настройки» → «Внешний вид» → «Окно», и он останется при любом размере.')},
             {'shots': [('ipad_cards', None)], 'narrow': True}),
            ('keypad', VIOLET, [],
             {'en': ('Quick from a keyboard', '⌘N writes a task, ⌘F finds anything, ⌘1 to ⌘6 open your lists, ⌘K completes. They work in a Russian layout too.'), 'ru': ('Быстро с клавиатуры', '⌘N — новая задача, ⌘F — поиск, ⌘1–⌘6 открывают списки, ⌘K отмечает задачу выполненной. В русской раскладке тоже работает.')}),
            ('paperLines', YELLOW, [],
             {'en': ('Ready-made lists', 'Packing, moving house, a dinner for friends: 42 lists already written. Find one by a word, pick up its card and turn it over to read. A short one becomes a task with a checklist, a long one a project.'), 'ru': ('Готовые списки', 'Сборы в дорогу, переезд, ужин для друзей: 42 списка уже написаны. Найдите нужный по слову, возьмите карточку и переверните, чтобы прочитать. Короткий станет задачей с чек-листом, большой — проектом.')},
             {'shots': [('ready_page', {'en': 'By topic', 'ru': 'По темам'}), ('ready_card', {'en': 'Turned over', 'ru': 'На обороте'})]}),
            ('eye', PINK, ['pro'],
             {'en': ('Zen, clean to read', 'Zen shows your words without Markdown’s marks, just as notes do. Tap to write, and the marks are back with the line still in its place. The sounds play on until you leave zen, even with the phone locked.'), 'ru': ('Дзен без лишних знаков', 'Дзен показывает текст без знаков Markdown, как и заметки. Коснитесь, чтобы писать: знаки вернутся, а строка останется на месте. Звуки играют, пока вы сами не выйдете из дзена, даже на заблокированном телефоне.')},
             {'shots': [('zen_read', {'en': 'Reading', 'ru': 'Чтение'}), ('zen_written', {'en': 'Writing', 'ru': 'Правка'})]}),
            ('share', BLUE, [],
             {'en': ('Notes as PDF, Word and more', 'Take a task or a note out as a file. TXT, Markdown and RTF are free; PDF, HTML, DOCX and JPG come with Pro. A JPG is drawn on the note’s own paper.'), 'ru': ('Заметки в PDF и Word', 'Задачу или заметку можно сохранить файлом. TXT, Markdown и RTF бесплатно, PDF, HTML, DOCX и JPG — в Pro. JPG рисуется на той же бумаге, что и заметка.')},
             {'shots': [('export_sheet', {'en': 'Seven kinds of file', 'ru': 'Семь форматов'}), ('export_picture', {'en': 'A JPG', 'ru': 'Картинка JPG'})]}),
        ],
        'rest': [
            ('new', [], {'en': 'On iPad, save a page from Safari as a task: Share, then Taskward.', 'ru': 'На iPad страницу из Safari можно сохранить задачей: «Поделиться», затем Taskward.'}),
            ('better', ['mac'], {'en': 'Sync Now is in the app’s menu.', 'ru': '«Синхронизировать» теперь есть в меню приложения.'}),
            ('fixed', [], {'en': 'What you’re writing stays when the window changes size.', 'ru': 'То, что вы пишете, остаётся на месте, когда меняется размер окна.'}),
            ('fixed', [], {'en': 'Calendar events are no longer cut short at large text sizes.', 'ru': 'События календаря больше не обрезаются при крупном тексте.'}),
        ],
    },
    {
        'v': '1.0.12', 'when': None, 'on': ['iphone', 'mac'],
        'line': {'en': 'A week on one card, three days side by side, a countdown to what’s next, and events you can drag.', 'ru': 'Неделя на одной карточке, три дня рядом, отсчёт до ближайшего и события, которые можно перетаскивать.'},
        'changes': [
            ('week', ORANGE, ['pro'],
             {'en': ('The week on one card', 'Turn your iPhone on its side, and home becomes the week: seven days with their events and tasks. On a Mac, ⌘7 brings seven days from today along the window’s foot, and so does picking up a task: drop it on any day.'), 'ru': ('Неделя на одной карточке', 'Поверните iPhone на бок, и главная станет неделей: семь дней с событиями и задачами. На Mac семь дней начиная с сегодняшнего появляются внизу окна по ⌘7 или когда вы берёте задачу: бросьте её на любой день.')},
             {'shots': [('week_phone', {'en': 'iPhone on its side', 'ru': 'iPhone на боку'}), ('week_mac', {'en': 'Along a Mac’s window', 'ru': 'Внизу окна на Mac'})], 'stack': True}),
            ('daysThree', BLUE, ['pro'],
             {'en': ('Three days side by side', 'The calendar lays three days next to each other by the hour. On a wide window, the whole week. Empty mornings and evenings fold away until you need them.'), 'ru': ('Три дня рядом', 'Календарь показывает три дня рядом по часам, а в широком окне всю неделю. Пустые утро и вечер свёрнуты, пока не понадобятся.')},
             {'shots': [('three_days', None)], 'narrow': True}),
            ('reminder', VIOLET, ['pro'],
             {'en': ('Countdown to what’s next', 'On iPhone, a notification ten minutes before each event, with Join or Directions. An hour ahead, a countdown on the Lock Screen and in the Dynamic Island; once it starts, how far along it is.'), 'ru': ('Отсчёт до ближайшего', 'На iPhone за десять минут до каждого события приходит уведомление, из него можно подключиться к звонку или открыть маршрут. За час до начала на экране блокировки и в Dynamic Island идёт отсчёт, а потом видно, сколько уже прошло.')},
             {'shots': [('coming_live_before', {'en': 'Before', 'ru': 'До начала'}), ('coming_live_now', {'en': 'Under way', 'ru': 'Уже идёт'})]}),
            ('move', GREEN, ['pro'],
             {'en': ('Events, moved by hand', 'Drag a calendar event to another time or day. If others are invited, Taskward asks first. There’s an Undo.'), 'ru': ('События можно перетаскивать', 'Перетащите событие календаря на другое время или день. Если в нём есть другие участники, Taskward сначала спросит. Перенос можно отменить.')},
             {'shots': [('event_move', None)], 'narrow': True}),
            ('lightTheme', YELLOW, ['pro'],
             {'en': ('The sun on your day', 'The sun goes down beside your day as it does outside, and the moon comes up after it. What’s on now fills with ink as time passes, what’s over folds into a line, and free time opens on tasks that would fit there.'), 'ru': ('Солнце на вашем дне', 'Солнце опускается рядом с вашим днём, как за окном, а за ним поднимается луна. Текущее событие постепенно заливается чернилами, прошедшие сворачиваются в строку, а в свободном времени видны задачи, которые туда подойдут.')},
             {'shots': [('sun', {'en': 'Under way', 'ru': 'Сейчас идёт'}), ('free', {'en': 'Free time, opened', 'ru': 'Свободное время'})]}),
            ('note', PINK, [],
             {'en': ('Notes, clean to read', 'Notes of tasks and projects read without Markdown’s marks: circles for boxes, dots for lists, links by their names. Tap to write, and every mark is back.'), 'ru': ('Заметки без лишних знаков', 'Заметки задач и проектов читаются без знаков Markdown: вместо скобок кружки, вместо дефисов точки, ссылки по названию. Коснитесь, чтобы писать, и все знаки вернутся.')},
             {'shots': [('notes_read', {'en': 'Reading', 'ru': 'Чтение'}), ('notes_written', {'en': 'Writing', 'ru': 'Правка'})]}),
        ],
        'rest': [
            ('new', ['pro'], {'en': 'Invitations are counted in Today, one tap from answering.', 'ru': 'Приглашения видны в «Сегодня»: одно касание — и можно ответить.'}),
            ('new', ['pro'], {'en': 'Tap free time in the calendar for tasks that fit there.', 'ru': 'Коснитесь свободного времени в календаре — появятся задачи, которые туда подойдут.'}),
            ('new', ['pro'], {'en': 'Share an event as text: when, where and the link.', 'ru': 'Событием можно поделиться текстом: когда, где и ссылка.'}),
            ('better', [], {'en': 'A task’s circle and title glide from the list to its card and back.', 'ru': 'Кружок и название задачи перелетают из списка в карточку и обратно.'}),
            ('better', [], {'en': 'More than five guests on an event fold into a line.', 'ru': 'Если в событии больше пяти участников, список сворачивается.'}),
            ('better', [], {'en': 'Calendars look for changes by themselves while the app is open.', 'ru': 'Пока приложение открыто, календари сами проверяют изменения.'}),
            ('fixed', [], {'en': 'A task moved past its deadline no longer shows on two days.', 'ru': 'Задача, перенесённая за свой срок, больше не видна сразу на двух днях.'}),
            ('fixed', [], {'en': 'Hours beside the calendar stay on one line at any text size.', 'ru': 'Часы рядом с календарём не переносятся на вторую строку при любом размере текста.'}),
        ],
    },
    {
        'v': '1.0.11', 'when': (2026, 12, 24), 'on': ['iphone', 'mac'],
        'line': {'en': 'A deck in its box, cards behind Today your way, a Card widget, and a desk lit by the hour.', 'ru': 'Колода в коробке, свои карточки за «Сегодня», виджет-карточка и стол, освещённый по времени суток.'},
        'changes': [
            ('magic', GREEN, [],
             {'en': ('A deck in its box', 'The first launch opens on a box: turn it, peel off the seal, open the flap and draw out the cards, each one going into the holder. The ready sets come in boxes of their own too, and My own comes in a mustard box with doodles and your name on its label.'), 'ru': ('Колода в коробке', 'Первый запуск начинается с коробки: покрутите её, снимите пломбу, откройте крышку и достаньте карточки — каждая ляжет в держатель. Готовые наборы теперь тоже в своих коробках, а «Свой» приходит в горчичной коробке с дудлами и вашим именем на этикетке.')},
             {'shots': [('boxes', None)]}),
            ('cardFile', ORANGE, [],
             {'en': ('Cards behind Today', 'Pick up to three lists and projects to stand behind Today, or take a ready set: the sets’ boxes turn by like a carousel.'), 'ru': ('Карточки за «Сегодня»', 'Выберите до трёх списков и проектов, которые стоят за «Сегодня», или возьмите готовый набор: коробки наборов листаются каруселью.')},
             {'shots': [('holder', None)]}),
            ('list', BLUE, [],
             {'en': ('Card widget', 'Today, the Inbox or Notes on your iPhone’s Home Screen, drawn as the app draws its card. Medium, large, and the new tall size.'), 'ru': ('Виджет-карточка', '«Сегодня», «Входящие» или «Заметки» на экране «Домой» — такой же карточкой, как в приложении. Средний, большой и новый высокий размер.')},
             {'shots': [('widget_today', None), ('widget_inbox', None)]}),
            ('lightTheme', YELLOW, [],
             {'en': ('Light by the hour', 'The desk is lit as your day goes: low sun from the left in the morning, warm light from the right in the evening, a lamp at night. A card’s cut edge catches it, and the pen presses harder where it touches down.'), 'ru': ('Свет по времени суток', 'Стол освещён, как идёт ваш день: утром низкое солнце слева, вечером тёплый свет справа, ночью — лампа. Срез карточки ловит этот свет, а перо давит сильнее там, где касается бумаги.')},
             {'shots': [('light_morning', {'en': 'Morning', 'ru': 'Утро'}), ('light_evening', {'en': 'Evening', 'ru': 'Вечер'}), ('pen', {'en': 'The pen pressed', 'ru': 'Нажим пера'})]}),
            ('love', PINK, [],
             {'en': ('Birthdays in Today', 'A birthday among Today’s events sits on a sunflower patch, with confetti.'), 'ru': ('Дни рождения в «Сегодня»', 'День рождения среди событий «Сегодня» лежит на солнечно-жёлтой подложке, с конфетти.')},
             {'shots': [('birthday', None)], 'narrow': True}),
            ('eraser', VIOLET, [],
             {'en': ('Rubbed out', 'A task you delete is rubbed out by an eraser on its way to the Trash.'), 'ru': ('Стёрто ластиком', 'Удалённую задачу стирает ластик, пока она уходит в Корзину.')},
             {'shots': [('erased', None)], 'narrow': True}),
        ],
        'rest': [
            ('better', [], {'en': 'In Progress is pink now: red stays for what’s due.', 'ru': '«В работе» теперь розовый: красный остался для сроков.'}),
            ('better', [], {'en': 'The calendar button on the home bar shows today’s date.', 'ru': 'Кнопка календаря на нижней панели показывает сегодняшнее число.'}),
            ('better', [], {'en': 'Selecting a task right on home moves smoothly.', 'ru': 'Выделение задачи прямо на главной теперь плавное.'}),
            ('fixed', [], {'en': 'The Lock Screen week widget: its numbers no longer run together.', 'ru': 'Виджет недели на экране блокировки: цифры больше не слипаются.'}),
            ('better', ['mac'], {'en': 'Larger marks in the sidebar.', 'ru': 'Значки в боковой панели крупнее.'}),
            ('fixed', [], {'en': 'Steadier sync: Sync Now tries again after a passing error and says how it went.', 'ru': 'Синхронизация надёжнее: «Синхронизировать» повторяет попытку после случайной ошибки и говорит, чем всё кончилось.'}),
        ],
    },
    {
        'v': '1.0.10', 'when': (2026, 12, 14), 'on': ['iphone', 'mac'],
        'line': {'en': 'In Progress, a home bar of your own, and a calendar by the clock.', 'ru': 'Раздел «В работе», своя нижняя панель и календарь по часам.'},
        'changes': [
            ('progress', GREEN, [],
             {'en': ('In Progress', 'Every task with a signal in one place: the main ones on top, the rest below, and how many days each signal has stood. Thanks to Travis for the idea!'), 'ru': ('В работе', 'Все задачи с сигналом в одном месте: главное сверху, остальное ниже, и видно, сколько дней стоит каждый сигнал. Спасибо Трэвису за идею!')},
             {'shots': [('progress', None)], 'narrow': True}),
            ('sliders', ORANGE, [],
             {'en': ('Your own home bar', 'Pick what stands on home’s bar and drag it into the order you like. The rest waits under the three dots.'), 'ru': ('Своя нижняя панель', 'Выберите, что стоит на нижней панели, и перетащите в удобном порядке. Остальное ждёт под тремя точками.')},
             {'shots': [('home_bar', None)], 'narrow': True}),
            ('time', BLUE, [],
             {'en': ('Calendar by the clock', 'Under a month or a week, see the day as a list or a timeline. Drag a task onto the timeline to give it a time.'), 'ru': ('Календарь по часам', 'Под месяцем или неделей день можно смотреть списком или таймлайном. Перетащите задачу на таймлайн — и у неё появится время.')},
             {'shots': [('calendar_clock', None)], 'narrow': True}),
            ('reminder', VIOLET, [],
             {'en': ('Morning plan', 'Each morning, a notification with how many tasks today holds and the first three. Turn it on in Settings, under Reminders.'), 'ru': ('Утренний план', 'Каждое утро — уведомление: сколько задач на сегодня и первые три. Включается в Настройках, в разделе «Напоминания».')},
             {'shots': [('morning', None)], 'narrow': True}),
        ],
        'rest': [
            ('better', [], {'en': 'Settings in groups, with a short line under each one saying what it does.', 'ru': 'Настройки разбиты на группы, под каждой строкой — пара слов о том, что она делает.'}),
            ('new', [], {'en': 'Share an Idea in Settings: a letter straight to the developer.', 'ru': '«Поделиться идеей» в Настройках — письмо прямо разработчику.'}),
            ('new', ['mac'], {'en': 'Right-click a task to give it a signal.', 'ru': 'Правый клик по задаче — пункт «Сигнал».'}),
            ('fixed', [], {'en': 'Fixes for rare crashes.', 'ru': 'Исправлены редкие вылеты.'}),
        ],
    },
    {
        'v': '1.0.9', 'when': (2026, 12, 8), 'on': ['iphone', 'mac'],
        'line': {'en': 'New fonts, links at a glance, and new looks for the home bar.',
                 'ru': 'Новые шрифты, ссылки видно сразу и новые варианты нижней панели.'},
        'changes': [
            ('share', BLUE, [],
             {'en': ('Links at a glance', 'A task whose notes are just a link shows a link mark and the '
                     'site. In the Inbox they gather under Caught on the Web.'),
              'ru': ('Ссылки видно сразу', 'У задачи, где в заметке только ссылка, значок и название '
                     'сайта. Во «Входящих» такие задачи собираются в раздел «Поймано в сети».')},
             {'shots': [('links', None)], 'narrow': True}),
            ('note', VIOLET, [],
             {'en': ('New fonts', 'Inter and Open Runde in place of the system ones, smoother and softer.'),
              'ru': ('Новые шрифты', 'Inter и Open Runde вместо системных, ровнее и мягче.')},
             {'shots': [('font_inter', {'en': 'Inter', 'ru': 'Inter'}),
                        ('font_open_runde', {'en': 'Open Runde', 'ru': 'Open Runde'})]}),
            ('darkThemeFilled', ORANGE, [],
             {'en': ('New home bar looks', 'Graphite, black, blue ink and paper.'),
              'ru': ('Новые варианты нижней панели', 'Графит, чёрный, синие чернила и бумага.')},
             {'shots': [('bar_graphite', {'en': 'Graphite', 'ru': 'Графит'}),
                        ('bar_black', {'en': 'Black', 'ru': 'Чёрный'}),
                        ('bar_ink', {'en': 'Blue ink', 'ru': 'Синие чернила'}),
                        ('bar_paper', {'en': 'Paper', 'ru': 'Бумага'})]}),
        ],
        'rest': [
            ('better', [], {'en': 'Calendar events in Today sit on a patch of their own.',
                            'ru': 'События календаря в «Сегодня» лежат на своей подложке.'}),
            ('better', [], {'en': 'Task circles in widgets are drawn by hand, as in the app.',
                            'ru': 'Кружки задач в виджетах нарисованы от руки, как в приложении.'}),
            ('better', ['mac'], {'en': 'Text sized like the sidebar, right-click a link for its menu, '
                                       'hand-drawn circles in the menu bar.',
                                 'ru': 'Текст размером с боковую панель, правый клик по ссылке открывает '
                                       'её меню, кружки в строке меню нарисованы от руки.'}),
            ('fixed', [], {'en': 'Small fixes.', 'ru': 'Мелкие исправления.'}),
        ],
    },
    {
        'v': '1.0.8', 'when': (2026, 12, 2), 'on': ['iphone', 'mac'],
        'line': {'en': 'Tags in colour, and a second set of icons.',
                 'ru': 'Теги в цвете и второй набор иконок.'},
        'changes': [
            ('tag', ORANGE, ['pro'],
             {'en': ('Tag colours', 'Tap a tag in Settings → Tags and pick one of thirteen colours. The tag '
                     'wears it everywhere — in your lists, on a task, in the filter — and a dot marks the '
                     'colours other tags already use.'),
              'ru': ('Цвета тегов', 'Нажми на тег в Настройках → Теги и выбери один из тринадцати цветов. '
                     'Тег будет в нём везде — в списках, в задаче, в фильтре, — а точка показывает, какие '
                     'цвета уже заняты другими тегами.')}),
            ('magic', VIOLET, [],
             {'en': ('Fine lines', 'A second set of icons: thin and even in place of the hand-drawn ones, '
                     'all through the app. Settings → Appearance → Icons.'),
              'ru': ('Тонкие линии', 'Второй набор иконок: тонкие и ровные вместо рисованных — во всём '
                     'приложении. Настройки → Внешний вид → Иконки.')}),
        ],
        'rest': [],
    },
    {
        'v': '1.0.7', 'when': (2026, 12), 'on': ['iphone', 'mac'],
        'line': {'en': 'Link previews, room to write in a new task, and a quicker app.',
                 'ru': 'Превью ссылок, место для письма в новой задаче и приложение быстрее.'},
        'changes': [
            ('share', BLUE, [],
             {'en': ('Link previews', 'Hold a link in a task’s notes and choose Load Preview: its picture, '
                     'title and site appear under the notes.'),
              'ru': ('Превью ссылок', 'Удерживай ссылку в заметках задачи и выбери «Подгрузить превью»: '
                     'картинка, заголовок и сайт появятся под заметками.')}),
            ('add', GREEN, [],
             {'en': ('Room to write', 'A new task has more space for notes, and on iPhone it opens at the '
                     'top of the screen, above the keyboard.'),
              'ru': ('Есть где писать', 'В новой задаче больше места для заметок, а на iPhone она '
                     'открывается вверху экрана, над клавиатурой.')}),
            ('time', ORANGE, [],
             {'en': ('Smoother, lighter on the battery', 'Tasks open faster, and long lists stay quick.'),
              'ru': ('Плавнее и бережнее к батарее', 'Задачи открываются быстрее, длинные списки не '
                     'тормозят.')}),
        ],
        'rest': [
            ('better', [], {'en': 'Projects: a project’s notes right under its name, its tags below them.',
                            'ru': 'Проекты: заметки проекта сразу под названием, а теги — под ними.'}),
            ('better', [], {'en': 'The last project in the card file is shown whole above Today.',
                            'ru': 'Последний проект в картотеке виден целиком над «Сегодня».'}),
        ],
    },
    {
        'v': '1.0.6', 'when': (2026, 11, 30), 'on': ['iphone', 'mac'],
        'line': {'en': 'Writing in zen on any theme’s paper, and the desk you love under any palette.',
                 'ru': 'Дзен-письмо на бумаге любой темы, а любимый стол — под любой палитрой.'},
        'changes': [
            ('paperLines', VIOLET, ['pro'],
             {'en': ('Zen writing', 'A note, or a task’s notes, over the whole screen: lined, squared or '
                     'dotted paper in any theme, light or dark, with calm sounds while you write.'),
              'ru': ('Дзен-письмо', 'Заметка или описание задачи — на весь экран: бумага в линейку, клетку '
                     'или точку в любой теме, светлой или тёмной, и спокойные звуки, пока пишешь.')}),
            ('darkThemeFilled', ORANGE, [],
             {'en': ('The desk under any palette', 'The desk you picked now lies under any palette, with a '
                     'soft light falling across it from the top corner.'),
              'ru': ('Стол под любой палитрой', 'Выбранный стол теперь лежит под любой палитрой, а из '
                     'верхнего угла на него падает мягкий свет.')}),
            ('today', BLUE, ['mac'],
             {'en': ('Your day in the menu bar', 'Drawn like the calendar’s Day view: events as blocks with '
                     'their place’s map, timed tasks with their signals. Back to Today in one click.'),
              'ru': ('День в строке меню', 'Нарисован как вид «День» в календаре: события блоками с картой '
                     'места, задачи со временем и их сигналы. К «Сегодня» — одним щелчком.')}),
        ],
        'rest': [
            ('new', [], {'en': 'Join an event’s video call in one tap from its card.',
                         'ru': 'Видеозвонок события — одним нажатием с его карточки.'}),
            ('better', [], {'en': 'Notes: a cleaner list, each note lined up with its heading.',
                            'ru': 'Заметки: список чище, каждая заметка вровень со своим заголовком.'}),
            ('new', [], {'en': 'Sharing into Taskward: clear a long page title in one tap.',
                         'ru': 'Отправка в Taskward: длинный заголовок страницы стирается одним нажатием.'}),
            ('fixed', [], {'en': 'A crash while typing your name.',
                           'ru': 'Вылет при вводе имени.'}),
        ],
    },
    {
        'v': '1.0.5', 'when': (2026, 11, 25), 'on': ['iphone', 'mac'],
        'line': {'en': 'Promo codes, right in the app.',
                 'ru': 'Промокоды — прямо в приложении.'},
        'changes': [
            ('pro', YELLOW, [],
             {'en': ('Redeem a promo code', 'Got a code for Taskward Pro? Settings → Redeem promo code, at '
                     'the very bottom.'),
              'ru': ('Ввести промокод', 'Есть промокод на Taskward Pro? Настройки → «Ввести промокод», в '
                     'самом низу.')}),
        ],
        'rest': [
            ('fixed', [], {'en': 'Smaller fixes.', 'ru': 'Мелкие исправления.'}),
        ],
    },
    {
        'v': '1.0.4', 'when': (2026, 11), 'on': ['iphone', 'mac'],
        'line': {'en': 'Never miss a meeting on the Mac, and steadier sync.',
                 'ru': 'На Маке не пропустить встречу, а синхронизация — надёжнее.'},
        'changes': [
            ('reminderFilled', RED, ['mac'],
             {'en': ('Meeting reminders', 'Five minutes before an event, a card along the bottom of the '
                     'screen with Join for Zoom, Meet and other calls; as it starts, the whole screen. '
                     'Snooze or dismiss from the keyboard. On in Settings → Calendar Events.'),
              'ru': ('Напоминания о встречах', 'За пять минут до события внизу экрана — карточка с кнопкой '
                     '«Подключиться» для Zoom, Meet и других созвонов, а в момент начала — на весь экран. '
                     'Отложить или закрыть можно с клавиатуры. Включается в Настройках → События '
                     'календаря.')}),
            ('backup', GREEN, [],
             {'en': ('Steadier sync', 'Your tasks get between your devices more reliably.'),
              'ru': ('Синхронизация надёжнее', 'Задачи надёжнее доходят между устройствами.')}),
        ],
        'rest': [
            ('better', ['mac'], {'en': 'The focus timer fits a short window.',
                                 'ru': 'Таймер фокуса помещается в невысокое окно.'}),
            ('fixed', [], {'en': 'Smaller fixes.', 'ru': 'Мелкие исправления.'}),
        ],
    },
    {
        'v': '1.0.3', 'when': (2026, 11), 'on': ['iphone', 'mac'],
        'line': {'en': 'A focus timer that sounds like a kitchen timer, and sounds to work by.',
                 'ru': 'Таймер фокуса звучит как кухонный, и фон для работы.'},
        'changes': [
            ('tomato', RED, [],
             {'en': ('The focus timer, reworked', 'It remembers your lengths, lets you set the long break, '
                     'and sounds like a kitchen timer: a clicking knob, the last seconds ticked, a little '
                     'bell at the end.'),
              'ru': ('Таймер фокуса стал лучше', 'Помнит твои длительности, долгий перерыв настраивается, '
                     'а звучит как кухонный таймер: щёлкает ручка, тикают последние секунды, в конце '
                     'звенит колокольчик.')}),
            ('voice', GREEN, [],
             {'en': ('Sounds while you focus', 'Rain, a storm, a forest, a fire, piano — layer up to three.'),
              'ru': ('Фон для работы', 'Дождь, гроза, лес, костёр, пианино — до трёх звуков сразу.')}),
            ('magic', VIOLET, ['mac'],
             {'en': ('Ask an assistant to plan your day', 'Claude and other assistants work with your tasks '
                     'right in Taskward, over MCP. <a href="{assistants}">How it works</a>'),
              'ru': ('Попроси ассистента спланировать день', 'Claude и другие ассистенты работают с твоими '
                     'задачами прямо в Taskward, через MCP. <a href="{assistants}">Как это устроено</a>')}),
        ],
        'rest': [
            ('new', [], {'en': 'A Pomodoro timer with no task, from ⋯ on home.',
                         'ru': 'Помодоро-таймер без задачи — в ⋯ на главной.'}),
            ('new', [], {'en': 'Events with a place show their map, opened in Apple Maps, Google Maps or '
                               'Yandex Maps — your pick.',
                         'ru': 'У событий с местом есть карта, а открывается место в Apple Картах, Google '
                               'Картах или Яндекс Картах — на твой выбор.'}),
            ('new', [], {'en': 'Birthdays stand out: a cake, the name and the age.',
                         'ru': 'Дни рождения видно сразу: торт, имя и возраст.'}),
            ('better', [], {'en': 'Tags can be grouped and arranged by drag in Settings.',
                            'ru': 'Теги можно группировать и переставлять перетаскиванием в Настройках.'}),
            ('new', [], {'en': 'The system’s rounded font, a new pick in Appearance.',
                         'ru': 'Новый шрифт во Внешнем виде — системный скруглённый.'}),
            ('new', ['mac'], {'en': 'Today in the menu bar.',
                              'ru': 'Сегодняшний день в строке меню.'}),
            ('better', [], {'en': 'Empty lists greet you with a little animal.',
                            'ru': 'Пустые списки встречают зверушкой.'}),
            ('fixed', [], {'en': 'Many smaller fixes.', 'ru': 'Много мелких исправлений.'}),
        ],
    },
    {
        'v': '1.0.1', 'when': (2026, 11), 'on': ['iphone', 'mac'],
        'line': {'en': 'Taskward comes to iPhone, and the Mac gets its menu bar.',
                 'ru': 'Taskward появился на iPhone, а на Маке — строка меню.'},
        'changes': [
            ('knight', BLUE, [],
             {'en': ('Taskward on iPhone', 'The first version for iPhone: Today in front, the other lists in '
                     'a wooden holder behind it, kept in step with your Mac through your own iCloud.'),
              'ru': ('Taskward на iPhone', 'Первая версия для iPhone: «Сегодня» впереди, остальные списки — '
                     'в деревянной подставке за ним, вровень с Маком через твой собственный iCloud.')}),
            ('today', ORANGE, ['mac'],
             {'en': ('The day in your menu bar', 'The week or the month, the date, upcoming events and '
                     'clocks for the cities you pick.'),
              'ru': ('День в строке меню', 'Неделя или месяц, дата, ближайшие события и часы выбранных '
                     'городов.')}),
            ('tomato', RED, [],
             {'en': ('A focus timer', 'For any task, with soft chimes.'),
              'ru': ('Таймер фокуса', 'Для любой задачи, с мягким звоном.')}),
        ],
        'rest': [
            ('new', [], {'en': 'Sort your Inbox card by card.',
                         'ru': 'Разбор «Входящих» карточка за карточкой.'}),
            ('new', [], {'en': 'Keep a task with just notes or a checklist, no title needed.',
                         'ru': 'Задача может быть из одних заметок или чек-листа, без заголовка.'}),
            ('new', ['mac'], {'en': 'Keyboard shortcuts, hover, a resizable sidebar and Quick Find on top.',
                              'ru': 'Горячие клавиши, наведение мышью, боковая панель меняет ширину, быстрый '
                                    'поиск сверху.'}),
            ('better', [], {'en': 'Upcoming shows the whole week; all-day events, past events folded away.',
                            'ru': 'В «Планах» видна вся неделя; события на весь день, прошедшие '
                                  'свёрнуты.'}),
            ('fixed', [], {'en': 'Sync fixes.', 'ru': 'Исправления синхронизации.'}),
            ('fixed', ['mac'], {'en': 'The app no longer crashes on Quit.',
                                'ru': 'Приложение больше не падает при выходе.'}),
        ],
    },
    {
        'v': '1.0', 'when': (2026, 11, 12), 'on': ['mac'],
        'line': {'en': 'The first Taskward, on the Mac.',
                 'ru': 'Первый Taskward, на Маке.'},
        'changes': [],
        'first': {
            'en': ['Every list a paper card on your desk: Inbox, Today with This Evening, Upcoming, Anytime '
                   'and Someday.',
                   'Projects and areas, headings, tags, deadlines and reminders.',
                   'Signals on a task’s circle: in progress, delegated, waiting and more.',
                   'No account, no ads: everything kept in your own iCloud.',
                   'Taskward Pro, by the month, the year, or once for good.'],
            'ru': ['Каждый список — бумажная карточка на столе: «Входящие», «Сегодня» с «Этим вечером», '
                   '«Планы», «В любое время» и «Когда-нибудь».',
                   'Проекты и области, заголовки, теги, дедлайны и напоминания.',
                   'Сигналы на кружке задачи: в работе, поручено, жду и другие.',
                   'Без аккаунта и рекламы: всё хранится в твоём собственном iCloud.',
                   'Taskward Pro — на месяц, на год или навсегда.'],
        },
        'rest': [],
    },
]
