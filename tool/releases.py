"""What's new: every version of Taskward, the newest first, in both languages — from the
What's New each one went to the App Store with (App Store Connect, en-US and ru).

A version: its number; when it came out — a day, a month, or None while it is on review; its
platforms; a line of what it is about; its two or three changes that matter, each with a mark
from the icons' sprite and a colour, as the app marks its lists; and the rest, each labelled
new, better or fixed. 'mac' marks what is the Mac's alone, 'pro' what is Pro's.

A change may end on its pictures: pieces of the app's screen (`shots`, each a name and what it
is called under it, or None), cut out by the app's tool/shots/site_news_test.dart and laid in by
`python3 tool/assets.py news`; `narrow` for one standing up, shown at a phone's width.
"""

# Mark colours, the lists' own in the app (list_hint's markers).
BLUE, RED, GREEN, ORANGE, VIOLET, YELLOW = '#4AA8F0', '#FF6B5E', '#3FB27F', '#FFA23A', '#7E68CF', '#E7B92F'

RELEASES = [
    {
        'v': '1.0.9', 'when': (2026, 12, 8), 'on': ['iphone', 'mac'],
        'line': {'en': 'New fonts, links at a glance, and new looks for the home bar.',
                 'ru': 'Новые шрифты, ссылки видно сразу и новые варианты нижней панели.'},
        'changes': [
            ('export', BLUE, [],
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
            ('export', BLUE, [],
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
