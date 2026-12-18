# Каталог AI Skills Library

> Автоматически сгенерированный индекс. Не редактируй вручную; обнови исходную карточку и запусти scripts/build_catalog.py.

**Записей:** 19 · Skills: 4 · Агенты: 12 · Интеграции: 3

## Skills

| Название | Направление | Статус | Tier | Оценка | Источник / тип | Проверено |
| --- | --- | --- | --- | --- | --- | --- |
| [Приём и декомпозиция задач](skills/core/task-intake/SKILL.md) | core | draft | unassessed | — | internal | 2026-12-18 |
| [Работа с существующим программным репозиторием](skills/development/software-project-workflow/SKILL.md) | development | draft | unassessed | — | internal | 2026-12-18 |
| [Проверка документов по источнику и требованиям](skills/office/document-quality-check/SKILL.md) | office | draft | unassessed | — | internal | 2026-12-18 |
| [Аудит внешних решений и источников](skills/research/research-audit/SKILL.md) | research | draft | unassessed | — | internal | 2026-12-18 |

## Профили агентов

| Роль | Направление | Статус | Основные Skills |
| --- | --- | --- | --- |
| [Бизнес-аналитик и Product-специалист](agents/business/business-analyst/AGENT.md) | business | draft | research-audit |
| [Главный координатор](agents/coordination/main-coordinator/AGENT.md) | coordination | draft | task-intake, research-audit, document-quality-check |
| [UI/UX и визуальный дизайнер](agents/design/ui-ux-designer/AGENT.md) | design | draft | research-audit |
| [Инженер-разработчик ПО](agents/development/software-engineer/AGENT.md) | development | draft | software-project-workflow |
| [DevOps и инженер инфраструктуры](agents/devops/devops-engineer/AGENT.md) | devops | draft | software-project-workflow |
| [Специалист по обучению и учебным работам](agents/education/education-specialist/AGENT.md) | education | draft | document-quality-check, research-audit |
| [Финансовый аналитик и планировщик](agents/finance/finance-analyst/AGENT.md) | finance | draft | document-quality-check, research-audit |
| [Маркетолог и специалист по росту](agents/marketing/marketing-specialist/AGENT.md) | marketing | draft | research-audit |
| [Специалист по документам и Office](agents/development/document-specialist/AGENT.md) | office | draft | document-quality-check |
| [Независимый QA-проверяющий](agents/quality/qa-reviewer/AGENT.md) | quality | draft | document-quality-check, software-project-workflow |
| [Руководитель исследований](agents/research/research-lead/AGENT.md) | research | draft | research-audit |
| [Специалист по безопасности](agents/quality/security-reviewer/AGENT.md) | security | draft | research-audit, software-project-workflow |

## MCP, приложения, API и плагины

| Интеграция | Тип | Статус | Совместимость | Проверено |
| --- | --- | --- | --- | --- |
| [GitHub Connected App](integrations/apps/github-connector/INTEGRATION.md) | github-api-connector | verified | ChatGPT: connector; MCP: supported | 2026-12-18 |
| [Desktop Commander Remote](integrations/mcp/desktop-commander/INTEGRATION.md) | remote-desktop-mcp | verified | ChatGPT: connector; MCP: supported | 2026-12-18 |
| [TinyFish Browser Automation](integrations/apps/tinyfish-browser/INTEGRATION.md) | browser-automation | verified | ChatGPT: connector; MCP: supported | 2026-12-18 |

## Условные обозначения

- S — обязательный компонент ядра; A — сильная рекомендация; B — специализированное решение; C — эксперимент; D — не рекомендуется.
- unassessed означает, что оценка ещё не проводилась.
- candidate / draft / reviewing не следует считать готовой рекомендацией.
- Совместимость указывается раздельно для ChatGPT, MCP и внешнего runtime.

## Структура и правила

- Добавление и изменение записей: CONTRIBUTING.md.
- Архитектура: docs/architecture.md.
- Методика исследований: docs/research-methodology.md.
- Критерии оценки: docs/evaluation.md.
- Совместимость: docs/compatibility.md.
- Безопасность: SECURITY.md.
