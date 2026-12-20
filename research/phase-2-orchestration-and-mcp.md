# Phase 2 — оркестрация, MCP и интеграции

**Дата проверки:** 18.12.2026

## Вывод по архитектуре

Текущая модель слоёв L0–L5 остаётся пригодной. Содержательных причин менять корневую структуру не обнаружено. Phase 2 уточняет механизм выбора Skills и проверки внешних инструментов.

### Рекомендуемый рабочий цикл
1. Пользователь передаёт цель и критерии результата.
2. Координатор проверяет, является ли задача простой или требует декомпозиции.
3. По каталогу подбираются Skills и минимум профильных специалистов.
4. Каждая подзадача получает входы, ограничения, allowed tool surface и формат результата.
5. Независимые части выполняются параллельно; зависимые — последовательно.
6. QA проверяет артефакт по исходным acceptance criteria.
7. Security reviewer подключается к доступам, исполняемому коду, MCP, данным и production.
8. Координатор интегрирует результат и явно фиксирует непроверенные части.

### Важные ограничения

- Профиль агента не является самостоятельным запущенным процессом.
- Наличие Skills в GitHub не означает автоматическую загрузку в ChatGPT.
- Отдельный framework необходим только при создании внешнего agent runtime.
- Параллельное исполнение имеет смысл только при независимых входах/выходах.
- Human approval нужен для денег, публикаций, доступа к данным, production и необратимых действий.

## Результат аудита MCP

Обнаружены:
- официальный MCP Registry как discovery source;
- официальный repository reference servers с прямым предупреждением о непригодности примеров к production без собственной проверки;
- community каталог awesome-mcp-servers;
- официальный GitHub MCP Server;
- Microsoft Playwright MCP;
- официальный Python SDK MCP;
- текущий Desktop Commander, реально подключённый в этой сессии.

Не подключались, не запускались и не устанавливались:
- GitHub MCP Server;
- Playwright MCP;
- новые Filesystem/Database MCP;
- Python SDK и другие dev packages.

Причина: Phase 2 запрещает подключение/установку без отдельного разрешения, а текущие Desktop Commander и GitHub connector уже покрывают часть задач.

## Результат по Desktop Commander

В этой сессии подтверждены локальные операции: проверка online, чтение директорий/файлов, создание папок, запись файлов и запуск PowerShell с чтением вывода. Это не полный аудит всех разрешений, не проверка безопасности реализации и не гарантия доступности устройства в будущих сессиях.

Новый Skill desktop-commander-safe-operations содержит ограниченный рабочий процесс. Он не расширяет разрешения приложения и не предлагает автоматический запуск неизвестных команд.

## Рекомендации MCP security

- начинать с read-only scope;
- не подключать неизвестный сервер с global filesystem или shell permissions;
- фиксировать точные инструменты и побочные действия;
- закреплять версии и проверять provenance;
- использовать sandbox без секретов;
- запрещать production и destructive side effects по умолчанию;
- проверять data flow, logging, token storage, host restrictions и prompt injection.

## Источники

- https://registry.modelcontextprotocol.io/
- https://github.com/modelcontextprotocol/servers
- https://github.com/punkpeye/awesome-mcp-servers
- https://github.com/github/github-mcp-server
- https://github.com/microsoft/playwright-mcp
- https://github.com/modelcontextprotocol/python-sdk
- https://desktopcommander.app/help/
- https://openai.github.io/openai-agents-python/
- https://docs.langchain.com/oss/python/langgraph/overview
