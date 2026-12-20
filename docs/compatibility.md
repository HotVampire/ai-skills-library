# Матрица совместимости

Совместимость фиксируется раздельно для формата Skill, ChatGPT, connector, MCP client и отдельного runtime. Эти уровни не взаимозаменяемы.

## Уровни и значения

| Измерение | Значения | Смысл |
|---|---|---|
| agent_skills | supported / partial / unsupported / unknown | Соответствует ли карточка открытому формату Agent Skills |
| chatgpt_native | manual-loading / native / connector / unsupported / unknown / not-applicable | Как Skill используется в ChatGPT; manual-loading означает, что файл нужно передать/загрузить в поддерживаемую среду, а не что он автоматически активируется из GitHub |
| chatgpt_connector | supported / partial / optional / not-applicable / unknown | Подключено ли отдельное приложение/интеграция ChatGPT; это не свойство самого формата Skill |
| mcp_client | supported / partial / optional / not-applicable / unknown | Можно ли подключить именно данную Integration как MCP server в конкретном клиенте. Не объявляй обычное ChatGPT app/connector MCP-сервером |
| external_runtime | supported / partial / optional / not-required / not-applicable / unknown | Нужен ли отдельный runtime, и подтверждена ли его работа |
| local_gui_cli | recommended / optional / not-required / not-applicable / unsupported / unknown | Нужна ли локальная программа/CLI/GUI для практического использования |

## Правила трактовки

- supported означает, что определённая комбинация клиент/версия/способ проверена. Всегда указывай scope доказательства.
- partial означает, что проверена только часть функций или существуют важные ограничения.
- manual-loading не означает автоматическую синхронизацию с GitHub.
- optional означает, что интеграция может быть полезна, но не является обязательной для Skill.
- not-required означает, что отдельный runtime не нужен для описанного использования в текущей конфигурации; это не обещает совместимость с произвольным runtime.
- not-applicable означает, что измерение не относится к данному типу сущности (например, обычный ChatGPT app не является MCP server).
- unknown означает, что доказательств недостаточно. Не заменять его на supported по сходству названий или протоколов.

## Особое различие: Skill, MCP и ChatGPT connector

- Agent Skill — пакет инструкций/ресурсов с SKILL.md.
- MCP server — отдельный процесс/сервис, который реализует MCP protocol и экспортирует tools/resources/prompts.
- ChatGPT connector/app — интеграция внутри ChatGPT с собственными permissions и инструментами.
- External runtime — отдельное приложение/SDK, которое должно самостоятельно загружать Skill и подключать инструменты.

Наличие MCP в названии интеграции или реализации MCP в одном хосте не доказывает доступность в любом MCP-клиенте. Для каждого клиента отдельно подтверждаются transport, authentication, tool surface and permissions.

## Требования к evidence

В integration card или Skill metadata указывай:
- название клиента и способ подключения;
- дату проверки;
- фактически проверенные функции;
- необходимые permissions;
- ограничения и непроверенные области.

Не утверждай cross-runtime compatibility только на основании Agent Skills format validation.
