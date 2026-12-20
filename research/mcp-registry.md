# Реестр MCP-серверов, SDK и каталогов

**Дата среза GitHub API:** 18.12.2026 UTC\
**Принцип:** регистрация или популярность MCP-сервера не являются подтверждением его безопасности и совместимости с текущей конфигурацией ChatGPT.

## 1. Каталоги и reference implementations

| Решение | Тип | Stars | Forks | Последний push (UTC) | Лицензия | Вывод |
|---|---|---:|---:|---|---|---|
| [modelcontextprotocol/registry](https://github.com/modelcontextprotocol/registry) | Официальный MCP Registry | 7 585 | 1 086 | 2026-12-18 13:29 | API NOASSERTION; в LICENSE описана миграция MIT → Apache-2.0, документы CC-BY-4.0 | Основной источник обнаружения опубликованных серверов. Listing не равен security certification |
| [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers) | Официальные reference servers | 92 996 | 12 089 | 2026-12-18 07:16 | Переходная модель: новые code/spec contributions Apache-2.0, документация CC-BY-4.0, часть старого кода остаётся MIT | README предупреждает, что серверы — учебные reference examples, не production-ready. Старые GitHub/PostgreSQL/прочие реализации могут быть archived |
| [punkpeye/awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers) | Community каталог MCP | 99 344 | 23 117 | 2026-12-16 21:59 | MIT для списка | Полезен для discovery; лицензия каждого включённого сервера проверяется отдельно. Нельзя трактовать curated list как аудит качества |

## 2. Кандидаты серверов и SDK

| Решение | Stars | Forks | Последний push (UTC) | Лицензия | Назначение | Статус |
|---|---:|---:|---|---|---|---|
| [github/github-mcp-server](https://github.com/github/github-mcp-server) | 35 367 | 5 576 | 2026-12-18 10:47 | MIT | Официальный MCP Server GitHub | Candidate; в текущей конфигурации уже есть подключённый GitHub connector, дублирующее подключение пока не требуется |
| [microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp) | 41 214 | 3 636 | 2026-12-17 23:28 | Apache-2.0 | Browser automation через Playwright и structured accessibility tree | Candidate; требует Node.js >=20 и отдельного MCP client; не установлен и не подключён |
| [modelcontextprotocol/python-sdk](https://github.com/modelcontextprotocol/python-sdk) | 25 197 | 4 272 | 2026-12-18 16:57 | MIT | Официальный Python SDK для создания MCP servers и clients | Candidate; полезен разработчику собственных интеграций, но не является готовым MCP server |
| [Desktop Commander Remote](https://desktopcommander.app/help/) | Не применимо | Не применимо | Проверка текущего сеанса 18.12.2026 | Не удалось проверить | Локальные файлы, терминал и процессы на разрешённом устройстве | Current-session verified scope: подключение, чтение/запись файлов, создание каталогов и PowerShell; полный security audit не проводился |

## 3. Практические наблюдения

### Официальный Registry
Registry — система discovery. Перед подключением необходимо проверить:
- canonical publisher и привязку registry record к реальному repository/package;
- версию и transport;
- перечень tools/resources/prompts;
- authentication и требуемые scopes;
- исходники, зависимости, install scripts и лицензию;
- server side-effects и сетевые обращения.

### Reference Servers
Официальный репозиторий отдельно предупреждает, что reference servers предназначены для обучения и демонстрации возможностей протокола. В частности, presence в modelcontextprotocol/servers не должна автоматически превращаться в рекомендацию к production. Архивированные старые реализации GitHub и PostgreSQL не следует считать актуальными официальными серверами.

### GitHub MCP
Официальный сервер существует и активно обновлялся на дату среза. Однако в текущем ChatGPT уже подключён GitHub connector, поэтому дополнительный MCP может только расширить возможности ценой второго набора permissions/credentials. Решение о подключении не требуется, пока не выявлена конкретная недостающая функция.

### Playwright MCP
Сильный кандидат для browser automation в standalone MCP clients. README и требования runtime нужно проверять вместе с безопасностью локальных/удалённых URL, cookies, file uploads, downloads и browser session. Node.js в рамках Phase 2 не устанавливался и не подтверждался; сервер не запускался.

### Python SDK
Нужен при разработке собственных MCP servers/clients, а не для простой работы с существующим connector. В текущей задаче не устанавливался.

## 4. Совместимость с текущим ChatGPT

| Уровень | Текущее состояние |
|---|---|
| Desktop Commander | Подключён и фактически использовался в этой сессии |
| GitHub connector | Подключён; API доступен с разрешениями аккаунта |
| TinyFish browser automation | Доступна через подключённое приложение |
| Прямое подключение новых MCP из этого репозитория | Не выполнялось |
| Playwright MCP / Filesystem MCP / Database MCP | Не подключены; требуют отдельного client/runtime и проверки |
| Наличие SKILL.md в GitHub | Само по себе не подключает его к ChatGPT |

## 5. Минимальный security checklist

До подключения любого сервера:
1. Проверить owner, license, release, commit activity и package provenance.
2. Прочитать исходный entry point и зависимости.
3. Проверить полный список инструментов и side effects.
4. Ограничить filesystem roots, hosts, database schemas и OAuth scopes.
5. Не предоставлять реальные секреты при первом запуске.
6. Запустить в sandbox без личных документов.
7. Проверить prompt injection и попытки выхода за разрешённые границы.
8. Сохранить version pin, конфигурацию и rollback procedure.

## 6. Источники

- MCP Registry: https://registry.modelcontextprotocol.io/
- MCP reference servers: https://github.com/modelcontextprotocol/servers
- Awesome MCP Servers: https://github.com/punkpeye/awesome-mcp-servers
- GitHub MCP Server: https://github.com/github/github-mcp-server
- Playwright MCP: https://github.com/microsoft/playwright-mcp
- MCP Python SDK: https://github.com/modelcontextprotocol/python-sdk
- Desktop Commander Help: https://desktopcommander.app/help/

## 2.1. Стоимость, оценка и приоритет

| Решение | Стоимость | Оценка качества | Приоритет дальнейшей проверки | Решение |
|---|---|---|---|---|
| MCP Registry | Публичный каталог / open-source компонент | Не оценивалась | A | Использовать для поиска и metadata discovery; не считать security certification |
| MCP reference servers | Исходники публичны, лицензирование зависит от файла/периода вклада | Не оценивалась | B | Использовать как reference implementation, не автоматически для production |
| Awesome MCP Servers | Публичный каталог MIT | Не оценивалась | A | Источник discovery; лицензии серверов проверять индивидуально |
| GitHub MCP Server | MIT, исходник публичный | Не оценивалась | B | Дублирует часть текущего GitHub connector; рассматривать при нехватке конкретных tools |
| Playwright MCP | Apache-2.0, исходник публичный | Не оценивалась | A | Хороший кандидат для browser automation после проверки Node/runtime и permissions |
| MCP Python SDK | MIT, исходник публичный | Не оценивалась | B | Нужен разработчику собственных MCP, не простому пользователю |
| Desktop Commander | Коммерческие условия и license не установлены этим аудитом | Проверена ограниченная сессия; общий score не присвоен | A | Уже доступен; отдельный security review остаётся частичным |

Inference/model API, hosting и cloud services могут иметь отдельную цену, даже если исходник MCP сервера бесплатен.
