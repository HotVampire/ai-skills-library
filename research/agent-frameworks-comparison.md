# Сравнение Agent Frameworks и runtime оркестрации

**Дата GitHub API snapshot:** 18.12.2026 UTC\
**Цель:** выбрать технологическую основу для потенциального внешнего orchestrator, не путать её с профилями AGENT.md и не устанавливать runtime в рамках Phase 2.

## 1. Сравнение

| Framework / repo | Stars | Forks | Последний push (UTC) | License | Основная модель | Что подходит лучше всего |
|---|---:|---:|---|---|---|---|
| [OpenAI Agents SDK](https://github.com/openai/openai-agents-python) | 31 361 | 5 266 | 2026-12-18 17:02 | MIT | Code-first agents, tools, handoffs, guardrails, sessions, MCP, tracing | Компактная программная координация с явными tool/handoff контрактами |
| [LangGraph](https://github.com/langchain-ai/langgraph) | 46 493 | 8 095 | 2026-12-18 18:12 | MIT | Stateful graph, checkpointing, durable execution, branching, HITL | Долгие workflow, состояние, retries, human approval и сложные ветвления |
| [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) | 419 | 2 708 | 2026-12-18 18:32 | MIT | Agents + workflows, Python/.NET, session state, type safety, telemetry | Организации, которым важны .NET/Python и Microsoft ecosystem |
| [CrewAI](https://github.com/crewAIInc/crewAI) | 62 021 | 9 578 | 2026-12-18 18:13 | MIT | Role-based crews, tasks, sequential/hierarchical flows | Быстрая сборка команды ролей и потоков с делегированием |
| [PydanticAI](https://github.com/pydantic/pydantic-ai) | 21 782 | 3 499 | 2026-12-18 19:46 | MIT | Typed Python agents, structured outputs, tools and dependency injection | Небольшие типизированные agent workflows и строгие контракты |
| [Agno](https://github.com/agno-agi/agno) | 43 549 | 6 472 | 2026-12-18 19:12 | Apache-2.0 | Agent platform: agents, teams, workflows, memory/storage and knowledge | Более полноценная агентная платформа с сохранением состояния и командами |
| [Google ADK Python](https://github.com/google/adk-python) | 22 721 | 4 581 | 2026-12-18 19:24 | Apache-2.0 | Code-first agent toolkit, evaluation and deployment | Python-first разработка с интеграцией Google Cloud/Vertex AI |
| [LangChain Deep Agents](https://github.com/langchain-ai/deepagents) | 32 097 | 4 566 | 2026-12-18 19:46 | MIT | Higher-level agent harness with planning/subagents/workspace patterns | Сложные исследовательские задачи с готовым harness поверх LangGraph |

Числа — моментальный снимок API, а не quality score. Особенно необычная пара stars/forks у Microsoft Agent Framework требует смотреть зрелость, документацию и историю, а не только adoption.

## 2. Сравнение по критериям

| Критерий | OpenAI Agents SDK | LangGraph | Microsoft Agent Framework | CrewAI | PydanticAI | Agno | Google ADK |
|---|---|---|---|---|---|---|---|
| Начать с малого | Очень хорошо | Средне | Средне | Хорошо | Очень хорошо | Хорошо | Хорошо |
| Stateful long-running workflows | Sessions, application-managed state | Сильная сторона | Встроенное state management | Flows/state | Требует архитектуры приложения | Storage/memory/workflows | Session/state integrations |
| Human-in-the-loop | Есть механизм | Глубокие interrupt/checkpoint паттерны | Явно заявлен workflow state | Есть human input/flow controls | Реализуется через приложение | Есть HITL capabilities | Зависит от workflow/runtime |
| MCP integration | Встроенные MCP tool servers | Через tools/integrations | В экосистеме framework | Tools/integrations | Через tools/integrations | Tools/integrations | Через tools/integrations |
| Наблюдаемость | Built-in tracing | LangSmith/собственные traces | Telemetry/observability | CrewAI tracing/observability | Pydantic/Logfire ecosystem | Monitoring/observability | ADK evaluation/telemetry |
| Контроль workflow | Handoffs и код приложения | Максимальный контроль графа | Явные workflows | High-level Flow/Crew | Код и typed contracts | Agents/teams/workflows | Agent orchestration workflows |
| Языки | Python и TypeScript | Python и TypeScript ecosystem | Python и .NET | Python | Python | Python ecosystem | Python/Java/TS SDK family, этот repo — Python |

## 3. Ключевые технические различия

### OpenAI Agents SDK
SDK позиционируется как лёгкий runtime с небольшим набором primitives: Agent, tools, handoffs, guardrails, sessions, MCP server tool calling и tracing. Хорошо подходит, когда приложение должно владеть execution loop, storage и approval decisions. SDK запускается в приложении; это не равнозначно подключению ещё одного агента к текущему ChatGPT.

### LangGraph
Низкоуровневый runtime для stateful graph workflows. Сильные стороны — graph state, checkpointing, durable execution, streaming и human-in-the-loop. Подходит для сложной долгой логики, но требует больше архитектуры и дисциплины разработчика. Не нужен для каждой простой задачи.

### Microsoft Agent Framework
Официальная документация называет его direct successor AutoGen и Semantic Kernel. Он объединяет их multi-agent abstractions с session state, type safety, filters, telemetry и explicit workflows. При выборе следует оценить maturity, миграцию и .NET/Python requirements; не строить новую архитектуру вокруг старых AutoGen/Semantic Kernel assumptions без проверки migration guidance.

### CrewAI
Сильная сторона — role-based crews и flows: удобно быстро задавать роли, задачи и последовательность/иерархию работы. Риск — чрезмерная декомпозиция на «агентов» без измеримой пользы и дублирование ролей.

### PydanticAI
Практичен, если нужен Python runtime с typed inputs/outputs, dependency injection и предсказуемыми схемами. Хороший кандидат для маленького solo-project orchestrator с узкой программной архитектурой.

### Agno
Более широкая платформа: agents, teams, workflows, memory, knowledge и storage. Потенциально сокращает количество собственного glue code, но увеличивает платформенную поверхность и стоимость сопровождения.

### Google ADK
Code-first toolkit с evaluation/deployment возможностями и тесной интеграцией Google ecosystem. Рассматривать при соответствующей модели, инфраструктуре и требованиях; не выбирать из-за одного названия или популярности.

### Deep Agents
Более высокий уровень абстракции для сложного agent harness, когда планирование, subagents и workspace нужны как готовые концепции. Перед внедрением сравнить с прямым использованием LangGraph, поскольку дополнительная абстракция может дублировать собственный coordinator.

## 4. Состояние legacy решений

- OpenAI Swarm — экспериментальная база/предшественник, не выбирать как основной актуальный runtime вместо Agents SDK.
- AutoGen и Semantic Kernel — Microsoft объявляет Agent Framework прямым successor; при миграции использовать официальные migration guides.
- Не делать вывод о будущем поддержки только по старой популярности проекта.

## 5. Рекомендация для нашей системы

### Сейчас
Не устанавливать framework. Текущая AI Skills Library остаётся независимой от runtime. AGENT.md — спецификации ролей, SKILL.md — переносимые компетенции, integrations — инструменты.

### Если появится отдельный Python orchestrator
1. Сначала сделать минимальный proof-of-concept на OpenAI Agents SDK или PydanticAI с одним supervisor и 2–3 tool roles.
2. Если потребуется долговременное состояние, branching, approvals и resumability — оценить LangGraph.
3. Если нужен .NET/Azure enterprise stack — проверить Microsoft Agent Framework.
4. CrewAI сравнить, если важна декларативная role/task team модель.
5. Agno/DeepAgents выбирать только если дополнительные platform capabilities реально сокращают разработку.

### Критерии выбора
На одинаковом наборе задач измерить success/acceptance rate, число лишних handoffs, стоимость, latency, failure recovery, trace completeness, безопасность и трудоёмкость сопровождения. Не выбирать framework только по stars.

## 6. Источники

- OpenAI Agents SDK: https://openai.github.io/openai-agents-python/
- OpenAI Agents SDK tracing: https://openai.github.io/openai-agents-python/tracing/
- LangGraph: https://docs.langchain.com/oss/python/langgraph/overview
- Microsoft Agent Framework: https://learn.microsoft.com/en-us/agent-framework/overview/
- CrewAI: https://docs.crewai.com/
- PydanticAI: https://ai.pydantic.dev/
- Agno: https://docs.agno.com/
- Google ADK: https://google.github.io/adk-docs/
- Deep Agents: https://docs.langchain.com/oss/python/deepagents/overview
