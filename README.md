# NewYearEvePremiere

Новогодний эфир для Windows. Музыка и видео идут по часам компьютера, а первый удар курантов приходится на местную полночь.

## Как смотреть

Выберите версию для Windows. В обеих версиях первый удар курантов прозвучит ровно в **00:00 по местному времени**. Все записи уже внутри EXE.

| Версия | Порядок эфира | Скачать |
| --- | --- | --- |
| [Оригинал · v1.0.0](https://github.com/ArcaneSeeker/NewYearEvePremiere/releases/tag/v1.0.0) | Музыка → куранты (без обращения) | [EXE](https://github.com/ArcaneSeeker/NewYearEvePremiere/releases/download/v1.0.0/NewYearEvePremiere.exe) |
| [Schulmann edition · v1.0.1](https://github.com/ArcaneSeeker/NewYearEvePremiere/releases/tag/v1.0.1) | Музыка → новогоднее обращение Екатерины Шульман → куранты | [EXE](https://github.com/ArcaneSeeker/NewYearEvePremiere/releases/download/v1.0.1/NewYearEvePremiere-Schulmann.exe) |

1. Запустите EXE. Если браузер не открылся, скопируйте в него адрес из окна программы.
2. Нажмите **Начать эфир**, проверьте громкость и оставьте вкладку и окно программы открытыми.

До начала вы увидите обратный отсчёт, а если эфир уже идёт — услышите текущую песню с нужного момента.

После боя курантов заиграет Патриотическая песня Глинки. Затем прозвучит *Happy New Year*, и плейлист пойдёт по кругу без обращения, курантов и гимна. С 1 по 7 января включительно плеер продолжает эфир с текущего момента, с 8 января ждёт следующего Нового года.

**Очередь** показывает время начала треков. Для репетиции откройте ⚙ и выберите **T через 45 с**. Через 45 секунд прозвучит первый удар. В Schulmann edition кнопка **К обращению** включит последние пять секунд «Щедрика» перед обращением. **Новый год** вернёт обычное расписание.

### Плейлист

1. Dean Martin — Let It Snow! Let It Snow! Let It Snow!
2. Bing Crosby — Winter Wonderland
3. Ella Fitzgerald — Sleigh Ride
4. Dean Martin — A Marshmallow World
5. Nat King Cole — Deck the Halls
6. The Beach Boys — Frosty the Snowman
7. Louis Armstrong, The Commanders — 'Zat You, Santa Claus?
8. Kay Starr — (Everybody’s Waitin’ for) The Man with the Bag
9. Frank Sinatra — Jingle Bells
10. Bobby Helms — Jingle Bell Rock
11. Brenda Lee — Rockin’ Around the Christmas Tree
12. Frank Sinatra — Come Fly with Me
13. Bobby Darin — Beyond the Sea
14. Frank Sinatra — The Way You Look Tonight
15. Perry Como — Magic Moments
16. Frank Sinatra — Strangers in the Night
17. Perry Como — Catch a Falling Star
18. ABBA — I Have a Dream
19. Хор Верьовки — Щедрик
20. Екатерина Шульман — Новогоднее обращение 2027 *(только Schulmann edition)*
21. Куранты
22. ABBA — Happy New Year

## Исходный код

### Структура проекта

| Путь | Назначение |
| --- | --- |
| `setup.bat`, `start.cmd` | Настройка окружения и запуск из исходников |
| `app.py` | Локальный сервер и чтение медиатеки |
| `playlist.json` | Порядок треков, названия и имена файлов |
| `web/` | Интерфейс, расписание, плеер и иконка |
| `media/` | Звук в `audio/`, клипы в `video/`, исходные материалы в `sources/` |
| `standalone.py`, `build_exe.py`, `build.bat` | Запуск и сборка автономного EXE |
| `schulmann.py`, `playlist_schulmann.json`, `web/schulmann.html` | Сервер, плейлист и интерфейс Schulmann edition |
| `start_schulmann.cmd`, `build_schulmann.bat`, `build_schulmann.py` | Запуск и сборка Schulmann edition |
| `diagnostics/` | Тесты переходов между роликами |

### Запуск из исходников

1. Установите Miniconda или Anaconda для Windows и распакуйте [исходный код v1.0.1](https://github.com/ArcaneSeeker/NewYearEvePremiere/archive/refs/tags/v1.0.1.zip). Он включает обе версии.
2. Распакуйте один архив медиатеки из [v1.0.0](https://github.com/ArcaneSeeker/NewYearEvePremiere/releases/tag/v1.0.0) рядом с `app.py`. Для Schulmann edition туда же распакуйте один архив обращения из [v1.0.1](https://github.com/ArcaneSeeker/NewYearEvePremiere/releases/tag/v1.0.1). Выберите 7z или RAR. Пароль для всех архивов — `4221`.
3. Запустите `setup.bat`. Для оригинала откройте `start.cmd`.

**Только для Schulmann edition** один раз извлеките звук из MP4. Установите FFmpeg и выполните в PowerShell из корня проекта:

```powershell
$video = (Get-ChildItem .\media\video -File -Filter '*ahP-_LYVYYk*.mp4').FullName
ffmpeg -n -i "$video" -map 0:a:0 -vn -c:a flac .\media\audio\schulmann.flac
```

Запускайте эту версию через `start_schulmann.cmd`.

### Как воспроизвести сборку EXE

Подготовьте медиа по инструкции выше и запустите `build.bat` для оригинала или `build_schulmann.bat` для Schulmann edition. При первой сборке понадобится интернет. Скрипт использует Python 3.14 и PyInstaller 6.22.3.

После сообщения `Ready` запустите EXE из `dist/` в пустой папке и проверьте переходы через меню ⚙.

### Свой плейлист

Откройте папку проекта в редакторе с ИИ-агентом. Подготовьте свои записи в отдельной папке и укажите их порядок, фон и момент, который должен совпасть с полуночью. Передайте агенту [готовый промпт для замены плейлиста](PLAYLIST.md).

Проверьте результат через `start.cmd`. В меню ⚙ выберите **T на начало** для проверки первой песни и **T через 45 с** для проверки финала. Чтобы получить EXE со своими записями, запустите `build.bat` заново.

### Архитектура

Python отдаёт страницу, список треков и медиа через локальный HTTP-сервер. Длительность каждой записи вычисляется по числу отсчётов и частоте дискретизации FLAC.

Браузер отсчитывает от времени первого удара **T** назад 30,938 секунды вступления и длительность всех предыдущих песен. По системным часам он определяет текущий трек и позицию внутри него.

Звук воспроизводится через Web Audio, видео — отдельно. Для треков без клипа сервер формирует непрерывный видеоряд камина из одного цикла `winter.mp4` и индекса `winter.header`.

## Права на медиаматериалы

Медиаматериалы приложены для личного ознакомления и не предназначены для коммерческого использования. Права на музыку, исполнения, записи и видео принадлежат их правообладателям. Публикация файлов не предоставляет разрешения на их дальнейшее распространение, публичное исполнение или коммерческое использование. Используйте материалы только при наличии соответствующих прав.
