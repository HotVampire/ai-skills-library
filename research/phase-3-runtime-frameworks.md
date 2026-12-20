# Исследование Agent Runtime и framework

**Дата проверки веб-документации:** 19.12.2026\
**Назначение:** выбрать технологическую основу для локального Python MVP, сохранив переносимость Skills и профилей.

## 1. Сравнение решений

| Решение | Сильные стороны по официальной документации | Ограничения/стоимость архитектуры для нашего MVP | Вывод |
|---|---|---|---|
| OpenAI Agents SDK | Небольшой набор primitives: agents, tools, handoffs, guardrails; MCP, sessions, HITL и tracing | Хорошо подходит для code-first agent loop, но его удобные primitives не должны становиться форматом Skills или профилей | Сильный кандидат на отдельный execution adapter |
| LangGraph | Низкоуровневые графы состояний; durable execution, streaming, interrupts, checkpointing и явный control flow | Отличен для долгих восстанавливаемых workflow; для коротких CLI-задач добавляет слой графового управления | Отложить до появления реальной потребности в сложном resumable workflow |
| PydanticAI | Типизированные входы/выходы, структурированный результат, широкий набор model providers, OpenAI-compatible endpoints, MCP, retries/timeouts и тестовые модели | Требует отдельной зависимости; возможности конкретного API зависят от provider/model. Сам по себе не заменяет прикладную маршрутизацию и политику разрешений | Лучший кандидат для первого сменного model/agent adapter |
| CrewAI | Flows управляют состоянием, событиями и ветвлением; Crews предоставляют role-based collaborative workers и делегирование | Высокоуровневая модель «команд» может провоцировать лишние экземпляры, если не ограничить её нашим Coordinator | Хорош для crew-oriented автоматизаций, не нужен как обязательный центр MVP |
| Microsoft Agent Framework / AutoGen | Agent Framework — прямой successor AutoGen и Semantic Kernel; официально объявлен v1.0 для Python и .NET в апреле 2026; workflows, state, telemetry, HITL, checkpoints | Зрелый и серьёзный кандидат, но широкий .NET/Python и enterprise workflow scope больше текущего локального CLI MVP | Рассматривать при появлении длительных enterprise workflows, сложного восстановления и Microsoft-stack требований |
| Google ADK | Code-first agents, graph workflows, multi-agent orchestration, evaluation, deployment и provider adapters, включая local models | Сильная интеграция с Google ecosystem; не даёт достаточного преимущества для первой небольшой реализации | Кандидат, если приоритетом станут Google Cloud/Gemini и ADK tooling |
| Semantic Kernel | Большой набор integrations и agent abstractions в Microsoft ecosystem | Microsoft называет Agent Framework его прямым successor; для новой разработки стоит ориентироваться на migration guidance, а не начинать с legacy-пути | Не выбирать отдельно для нового runtime |
| Agno | Agents/teams/workflows, memory/knowledge, tools/MCP, durable execution, approvals, observability и AgentOS | Более широкая платформа, чем требуется; больше инфраструктурной поверхности и решений, которые нужно сопровождать | Оценивать при переходе от локального CLI к hosted agent platform |

## 2. Технические выводы

### Model provider и structured outputs

PydanticAI предоставляет разные model providers, в том числе OpenAI-compatible provider для сторонних endpoint. Возможности OpenAI-compatible API нельзя считать одинаковыми для всех провайдеров: structured outputs, tool calls и другие функции нужно проверять отдельно для выбранного endpoint/model. Поэтому конфигурация runtime задаёт модель и provider независимо от Skills, а тесты включают deterministic mock.

### Workflow и жизненный цикл

LangGraph и Microsoft Agent Framework сильнее, когда требуются длительное состояние, checkpoints, interrupt/resume и контролируемые ветвления. Для текущих ограниченных задач достаточно небольшого task lifecycle в прикладном ядре; добавлять workflow engine только ради самого факта мультиагентности нецелесообразно.

### MCP

MCP — протокол между host/client/server, а не способ автоматически подключить инструмент только по наличию карточки интеграции. Версия спецификации, проверенная 19.12.2026, — 2026-07-28: stateless self-contained requests, per-request capability negotiation и опциональные extensions. Спецификация отдельно подчёркивает согласие пользователя, приватность данных и осторожное отношение к tool descriptions. Runtime должен запрашивать согласие на вызовы инструментов согласно собственной политике; для каждого MCP server нужен отдельный trust review.

### Skills portability

Agent Skills Specification определяет пакет вокруг каталога с обязательным `SKILL.md`; стандартизированные поля включают `name`, `description` и optional `license`, `compatibility`, string mapping `metadata`, экспериментальный `allowed-tools`. Спецификация не требует определённого Agent Framework. Поэтому файлы Skills остаются основным переносимым форматом, а runtime адаптирует только способ загрузки и исполнения.

## 3. Выбранная основа

**Выбран вариант 3 — гибридная архитектура: небольшой project-specific Runtime Core + PydanticAI adapter.**

- Core владеет task lifecycle, registries, routing, профилями-шаблонами, policy gates, ограничениями ресурсов, логированием и evaluation.
- PydanticAI используется только на границе выполнения model/agent calls; создаётся один экземпляр под выбранный профиль и задачу, после чего освобождается.
- Skills и AGENT profiles остаются независимыми Markdown/YAML-данными. В них не добавляются imports, PydanticAI classes, LangGraph nodes, CrewAI decorators или model-provider IDs.
- Интерфейс Engine Adapter позволяет заменить PydanticAI на OpenAI Agents SDK, LangGraph или другой runtime без изменения каталога Skills.
- MCP client не включается автоматически. В MVP доступны только явно зарегистрированные безопасные локальные инструменты; внешние MCP адаптеры подключаются после отдельного аудита и подтверждения.

Это не попытка создать универсальный framework. Core реализует только доменную логику AI Skills Library, не дублируя stateful workflow platform.

## 4. Приоритеты по остальным решениям

1. Сохранить OpenAI Agents SDK как резервный execution adapter, если нужен более простой handoff/tool runtime или sandbox support.
2. Перепроверить LangGraph, если появятся задачи на часы/дни, branching, checkpoints и восстановление после перезапуска.
3. Перепроверить Microsoft Agent Framework, если потребуется production .NET/Python integration и централизованные workflow.
4. Сравнить Google ADK, если появится Google Cloud/Gemini-first сценарий.
5. CrewAI/Agno не включать автоматически — сначала провести одинаковые evaluations и измерить рост качества относительно single-worker baseline.

## 5. Источники

- OpenAI Agents SDK: https://openai.github.io/openai-agents-python/
- OpenAI Agents SDK MCP: https://openai.github.io/openai-agents-python/mcp/
- LangGraph overview: https://docs.langchain.com/oss/python/langgraph/overview
- PydanticAI overview: https://pydantic.dev/docs/ai/overview/
- PydanticAI models/providers: https://pydantic.dev/docs/ai/models/overview/
- PydanticAI compatible APIs: https://pydantic.dev/docs/ai/models/compatible-apis/
- PydanticAI MCP: https://pydantic.dev/docs/ai/mcp/overview/
- CrewAI introduction: https://docs.crewai.com/en/introduction
- Microsoft Agent Framework overview: https://learn.microsoft.com/en-us/agent-framework/overview/
- Microsoft Agent Framework v1.0 announcement (03.04.2026): https://devblogs.microsoft.com/agent-framework/microsoft-agent-framework-version-1-0/
- Google ADK: https://adk.dev/
- Google ADK MCP: https://adk.dev/tools/mcp-tools/
- Agno SDK: https://docs.agno.com/features/sdk/overview
- Agent Skills Specification: https://agentskills.io/specification
- MCP Specification 2026-07-28: https://modelcontextprotocol.io/specification/2026-07-28

**Ограничение исследования:** обзор основан на официальной документации и публичных спецификациях. Это не нагрузочный benchmark и не полный аудит кода/лицензий каждой версии framework; для окончательной эксплуатации потребуется pin версий и повторяемые evaluations.
