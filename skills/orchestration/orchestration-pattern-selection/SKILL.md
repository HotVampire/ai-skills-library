---
name: "orchestration-pattern-selection"
description: "Selects the smallest suitable orchestration pattern for a task: direct execution, sequential workflow, parallel workers, supervisor routing, graph runtime or human approval. Use when designing multi-step or multi-agent systems."
license: Internal
compatibility: Portable Agent Skills file; host must provide the relevant tools and permissions.
metadata:
  id: "orchestration-pattern-selection"
  kind: "skill"
  category: "orchestration"
  subcategory: "architecture"
  display_name: "Выбор архитектуры оркестрации агентов"
  summary: "Выбирает минимально достаточную модель оркестрации — от одного исполнителя до stateful graph и supervisor-worker."
  source_type: "internal"
  source_url: ""
  upstream_repository: ""
  status: "draft"
  tier: "unassessed"
  rating: ""
  rating_rationale: "Внутренняя методика; требуется проверка на реальных задачах."
  priority: "high"
  pricing: "free"
  last_checked: "2026-12-18"
  last_activity: ""
  github_stars: ""
  github_forks: ""
  compatibility_matrix: "{\"agent_skills\":\"supported\",\"chatgpt_native\":\"manual-loading\",\"chatgpt_connector\":\"unknown\",\"mcp_client\":\"optional\",\"external_runtime\":\"not-required\",\"local_gui_cli\":\"optional\"}"
  security_review_status: "partial"
  security_risk_level: "medium"
  tags: "[\"orchestration\",\"agent-routing\",\"workflow\",\"human-in-the-loop\",\"state-management\"]"
  evidence: "[{\"title\":\"OpenAI Agents SDK\",\"url\":\"https://openai.github.io/openai-agents-python/\",\"checked_on\":\"2026-12-18\",\"notes\":\"Agents, tools, handoffs, guardrails, sessions, MCP tool calling and tracing.\"},{\"title\":\"LangGraph overview\",\"url\":\"https://docs.langchain.com/oss/python/langgraph/overview\",\"checked_on\":\"2026-12-18\",\"notes\":\"Low-level stateful graph runtime with persistence, durable execution and human-in-the-loop.\"},{\"title\":\"Microsoft Agent Framework overview\",\"url\":\"https://learn.microsoft.com/en-us/agent-framework/overview/\",\"checked_on\":\"2026-12-18\",\"notes\":\"Successor to AutoGen and Semantic Kernel with agents, workflows and state management.\"}]"
---

# Выбор архитектуры оркестрации агентов

## Назначение
Выбирать архитектуру под характер задачи, а не создавать мультиагентную систему ради количества профилей.

## Когда использовать
Используй при проектировании системы, делегировании междисциплинарной работы, задачах с несколькими этапами, долгим состоянием или требованиями к независимому контролю.

## Когда не использовать
Не привлекай отдельный framework, supervisor и worker agents для короткого ответа, одной правки или процесса, который проще выразить обычной функцией.

## Входные данные
Тип задачи, зависимости, ожидаемая продолжительность, возможность параллелизма, доступные модели/инструменты, требования к состоянию, цене, трассировке, безопасности и human approval.

## Процесс
1. Проверить, достаточно ли одного исполнителя и доступных Skills.
2. Если этапы последовательны и заранее известны, использовать детерминированный workflow.
3. Если есть независимые части, параллелить только их; каждому исполнителю задать узкий вход/выход.
4. Если выбор специалиста зависит от содержимого запроса, использовать router/supervisor с явными критериями передачи.
5. Если процесс должен переживать паузы, ошибки или подтверждения, оценить stateful graph/runtime.
6. Для внешних действий определить human-in-the-loop и уровни разрешений.
7. Передавать минимум контекста: задача, источники, ограничения, критерии, expected output.
8. Назначить одного интегратора результата.
9. Добавить независимые проверки и критерии завершения.
10. Измерить качество, latency, стоимость, количество вызовов и процент повторной работы.

## Выбор паттерна
- Direct: один ответственный исполнитель, простой запрос.
- Sequential: заданные зависимости, один шаг требует результата предыдущего.
- Parallel workers: независимые исследования/артефакты с единым финальным интегратором.
- Supervisor-worker: динамический выбор профильного исполнителя.
- Graph runtime: длительные процессы, persisted state, branching, resumability и approval pauses.
- Human-in-the-loop: публикации, деньги, production, доступы и необратимые изменения.

## Используемые инструменты
OpenAI Agents SDK — лёгкий agent loop, handoffs, guardrails, sessions, MCP tools, tracing.
LangGraph — низкоуровневый stateful graph, durable execution, checkpoints, streaming и HITL.
Microsoft Agent Framework — объединяет подходы AutoGen/Semantic Kernel, добавляет workflow/state management; рассматривать как текущий successor, а не считать старые SDK равнозначными по будущей поддержке.
CrewAI — более высокий уровень ролей, crews и flows.
PydanticAI — типизированный Python SDK и структурированные контракты.
Agno — agent/team/workflow platform с storage, memory и guardrails.
Google ADK — code-first toolkit; оценивать по целевому облаку и модели.

## Результат
Обоснованный выбор паттерна оркестрации, схема потока, список ролей и Skills, зависимости, правила передачи контекста, точки human approval и план независимой проверки.

## Контроль качества
Сравнивать альтернативы на одном сценарии. Измерять успешность по acceptance criteria, trace completeness, стоимость, время, число handoffs, error recovery и безопасность. LLM-as-judge не использовать как единственный критерий.

## Ограничения и безопасность
Наличие нескольких AGENT.md не означает наличие автономных процессов. Не запускать всех специалистов одновременно. Не давать агентам глобальные credentials, если задача допускает ограниченный токен или read-only доступ.

## Примеры
- Короткая правка Word: один документный специалист и контроль.
- Сравнение четырёх MCP: один исследователь, затем security review.
- Большой SaaS MVP: координатор, бизнес-аналитик, дизайнер, разработчик, QA и DevOps, подключаемые по зависимостям.

## Источники
https://openai.github.io/openai-agents-python/
https://docs.langchain.com/oss/python/langgraph/overview
https://learn.microsoft.com/en-us/agent-framework/overview/
https://docs.crewai.com/
