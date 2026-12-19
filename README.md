# Freedom Connect

Android-приложение для локальной обработки DPI без root и без удалённого VPN-сервера.

## Как работают службы

- **Telegram** — отдельный локальный MTProto/WebSocket-прокси. После запуска прокси на главном экране обязательно нажми **«Подключить Telegram»** и подтверди добавление прокси в Telegram. Одна только отметка Telegram в списке не применяет прокси в клиенте.
- **YouTube и Discord** — движок ByeByeDPI через системный Android VPN. Перед запуском выключи любой другой VPN: Android обычно разрешает только один активный VPN на профиль. Подтверди системный запрос Android.
- Кнопка питания запускает только выбранные службы. Кнопка **«Выбрать все три службы»** отмечает Telegram, YouTube и Discord.

## Проверка работы

1. Выключи сторонний VPN и Private DNS на время диагностики (если включён пользовательский DNS).
2. Отметь все три службы и нажми общий переключатель.
3. Подтверди запрос Android на VPN.
4. Для Telegram отдельно нажми **«Подключить Telegram»** и выбери установленный клиент.
5. Если YouTube или Discord не работают, открой **«Не работает? Исправить»**, выполни проверку стратегий и сохрани успешную стратегию.
6. В разделе **«Логи»** переключись между источниками **TG-WS** и **ByeByeDPI**, скопируй журнал и приложи его к сообщению об ошибке. Не публикуй секрет Telegram и личные данные.

## Ограничения

- Сборка APK и прохождение unit-тестов не доказывают, что DPI-обход работает в конкретной сети. Нужна проверка на реальном устройстве и операторе.
- Пятисекундная проверка стратегии — диагностика отдельных HTTPS-узлов, а не гарантия работы видео YouTube, голосовых каналов Discord или Telegram.
- Локальная обработка не меняет внешний IP и не шифрует весь интернет-трафик как коммерческий VPN.
- Режим SOCKS5 — только локальный прокси; сам по себе он не перенаправляет приложения, которые не настроены на этот прокси. Для обычного использования YouTube и Discord выбирай режим VPN.

## Сборка

GitHub Actions собирает ARM64 debug APK из закреплённого upstream-коммита, запускает Python/Kotlin unit-тесты и публикует APK как артефакт workflow.


## Quick diagnostics in 1.2.4
The automatic DPI scan is deliberately bounded to the first 10 candidates, with short connection/read timeouts. This is a quick first pass, not proof of operator compatibility. A later full scan can be added separately when diagnostics are needed.
The home screen uses rounded service cards, a distinct status panel, and a branded header. Telegram still uses the local TG-WS proxy: it can try built-in Cloudflare domains and user-provided Worker/CF domain lists; it is not a directory of independent public MTProto servers.
