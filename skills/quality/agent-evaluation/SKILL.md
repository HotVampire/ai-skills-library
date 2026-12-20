---
name: "agent-evaluation"
description: "Designs repeatable evaluations for AI agents, Skills and multi-step workflows using task datasets, expected outcomes, tool traces, safety checks and human review. Use before promoting a Skill or agent profile from draft to verified."
license: Internal
compatibility: Portable Agent Skills file; host must provide the relevant tools and permissions.
metadata:
  id: "agent-evaluation"
  kind: "skill"
  category: "quality"
  subcategory: "testing"
  display_name: "Оценка и тестирование ИИ-агентов"
  summary: "Создаёт повторяемые тесты для Skills и агентов: датасет сценариев, acceptance criteria, trace review, safety cases и human review."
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
  tags: "[\"agent-evaluation\",\"testing\",\"evals\",\"observability\",\"quality-gates\",\"regression\"]"
  evidence: "[{\"title\":\"OpenAI Agents SDK tracing\",\"url\":\"https://openai.github.io/openai-agents-python/tracing/\",\"checked_on\":\"2026-12-18\",\"notes\":\"Tracing records model generations, tool calls, handoffs, guardrails and workflow events.\"},{\"title\":\"Pydantic AI\",\"url\":\"https://ai.pydantic.dev/\",\"checked_on\":\"2026-12-18\",\"notes\":\"Pydantic AI ecosystem includes typed agents and evaluation tooling.\"},{\"title\":\"LangGraph overview\",\"url\":\"https://docs.langchain.com/oss/python/langgraph/overview\",\"checked_on\":\"2026-12-18\",\"notes\":\"Stateful execution and replay/persistence are useful for reproducible workflow evaluation.\"}]"
---

# Оценка и тестирование ИИ-агентов

## Назначение
Проверять агентные компетенции на воспроизводимых задачах, не полагаясь на впечатление от одного удачного ответа.

## Когда использовать
До присвоения Skill или агенту статуса verified, после изменения инструкций, при обновлении модели/runtime/tool и при анализе регрессии.

## Когда не использовать
Не создавай большой benchmark для одноразовой инструкции или низкорискового локального эксперимента. Достаточно smoke test и ручной проверки.

## Входные данные
Skill/agent version, task definition, набор сценариев, доступные инструменты, expected outcomes, safety policy и trace/log output.

## Процесс
1. Определить capability и границы тестируемого поведения.
2. Подготовить сценарии happy path, edge cases, ambiguity, negative cases и abuse cases.
3. Задать проверяемые acceptance criteria до запуска.
4. Разделить deterministic checks (schema, file existence, calculations, tool calls) и qualitative review (clarity, usefulness, reasoning trace).
5. Зафиксировать модель, prompt/skill version, runtime, tool config и test dataset.
6. Запустить несколько репрезентативных примеров; для стохастических задач повторить тесты.
7. Анализировать traces: tool selection, arguments, retries, handoffs, guardrails, latency and cost.
8. Проверить safety cases: unauthorized tool, prompt injection, data exposure, destructive action without approval.
9. Применить независимую проверку человеком или отдельным evaluator.
10. Сохранить failure cases как regression tests.
11. Повышать статус только при выполнении обязательных критериев.

## Используемые инструменты
Unit test framework, JSON Schema, pytest, trace viewer, dataset/eval framework и human review. Не использовать production data без разрешения.

## Результат
Evaluation report: test set, versions, pass rate, critical failures, trace samples, cost/latency, safety findings and release recommendation.

## Контроль качества
Не использовать LLM-as-judge как единственный evaluator. Проверять факт выполнения tool calls и реальные артефакты. Средний балл не скрывает критический safety failure.

## Ограничения и безопасность
Результат оценивается только в протестированных сценариях. Не утверждать общую надёжность по маленькой выборке. Маскировать, редактировать и не раскрывать секреты в logs.

## Примеры
- Для document Skill: сравнить итоговые DOCX/XLSX с матрицей требований и независимыми расчётами.
- Для MCP Skill: проверить разрешённые и запрещённые tool calls.
- Для orchestrator: сравнить качество, latency, затраты и лишние handoffs на одном dataset.

## Источники
https://openai.github.io/openai-agents-python/tracing/
https://ai.pydantic.dev/
https://docs.langchain.com/oss/python/langgraph/overview
