# Phase 2 — исследование Agent Skills и каталогов

**Дата:** 18.12.2026\
**Результат:** выбран открытый Agent Skills format и подготовлен внутренний стандарт, внешний каталог кандидатов и нормализованный генератор.

## 1. Что считается Skill

Skill — каталог с SKILL.md, содержащим YAML front matter и Markdown-инструкции; дополнительные scripts/, references/ и assets/ подключаются по необходимости. Он отличается от:
- prompt — одноразового/встроенного текста;
- agent profile — описания роли и ответственности;
- MCP server — исполняемой интеграции с tools/resources/prompts;
- framework — runtime и программной модели orchestration;
- plugin — упаковки нескольких поверхностей, например Skills, MCP config, agents и manifest.

Внутренний каталог разделяет эти сущности.

## 2. Формат и решение

Используется Agent Skills specification:
- обязательные name и description;
- name 1–64 chars, lowercase alphanumeric and hyphens, без краевых/двойных дефисов и совпадает с parent folder;
- description 1–1024 chars, объясняет назначение и момент активации;
- optional license, compatibility (до 500 chars), metadata (строковый mapping), allowed-tools;
- основной SKILL.md держится компактным; большие справочники размещаются отдельно и загружаются по мере необходимости.

В AI Skills Library внутренние атрибуты размещены в metadata, чтобы сохранить совместимость стандартных полей. Генератор нормализует их в JSON.

## 3. Кандидаты, которые стоит изучать дальше

| Источник | Что искать | Текущее решение |
|---|---|---|
| anthropics/skills | Образцы повторяемых skill packages, scripts и references | Не копировать без подтверждения license scope |
| microsoft/skills | Azure, SDK, AI Foundry, testing и agents | MIT repo; приоритет для Microsoft/Azure workflows |
| github/awesome-copilot | Community skills, agents, hooks, plugins, workflows | MIT repository; проверять individual third-party resources |
| MicrosoftDocs/Agent-Skills | Навыки на базе Learn docs и Azure | CC-BY-4.0; обязательна атрибуция |
| vercel-labs/agent-skills | Frontend, React/Next, Vercel optimization | Формат совместим; license требует уточнения |
| Owl-Listener/designer-skills | UX research, design systems, UI, interaction, visual critique | MIT repo, Claude Code/Gemini CLI ecosystem |
| AlpaZZ/office-agent-skills | DOCX/XLSX/PPTX and reference verification | MIT repo; малый adoption, нужен code audit |
| openai/plugins | Skills, MCP, apps и agents в составе Codex plugins | Plugin-level license; отдельные manifest могут быть Proprietary |

Метрики и точные источники — в research/external-skills-registry.md.

## 4. Что адаптировано внутри

Созданы или расширены 20 внутренних Skills:

- Координация: task-intake, orchestration-pattern-selection.
- Research и авторинг: research-audit, agent-skill-authoring.
- Development: software-project-workflow, python-development, web-development, api-integration.
- Design: ui-ux-design-critique.
- Office и education: document-quality-check, rubric-driven-education.
- QA и security: qa-test-planning, agent-evaluation, mcp-server-security-review.
- Local automation/DevOps: desktop-commander-safe-operations, release-management.
- Business: saas-validation, financial-modeling.
- Technical: technical-calculation-check.
- Writing: editorial-quality-review.

Все новые/переформатированные Skills имеют статус draft и tier unassessed. Это собственные процедуры, не копии сторонних репозиториев.

## 5. Лицензии и использование

- MIT: допускает адаптацию с сохранением уведомлений и лицензии; обязательны требования конкретного LICENSE.
- Apache-2.0: требует включения текста лицензии и соблюдения notice/patent terms.
- CC-BY-4.0: требует атрибуции, ссылки на лицензию и указания изменений.
- Proprietary/unknown: не использовать как источник копируемого текста без отдельного разрешения.
- Публичный GitHub без LICENSE не даёт автоматического права на копирование.

## 6. Что не завершено

- Не выполнен полный поиск сотен специализированных Skills.
- Не проверены все файлы и зависимости отобранных внешних проектов.
- Не выполнены sandbox tests чужих Skills.
- Не запущен официальный skills-ref validator; установка запрещена без разрешения.
- Не выполнено полное покрытие языков C/C++/C#/Java/PHP/Go/Rust и мобильной/игровой разработки.
- Внешние материалы не импортировались.

## 7. Источники

https://agentskills.io/specification\
https://github.com/anthropics/skills\
https://github.com/microsoft/skills\
https://github.com/github/awesome-copilot\
https://github.com/MicrosoftDocs/Agent-Skills\
https://github.com/vercel-labs/agent-skills\
https://github.com/Owl-Listener/designer-skills\
https://github.com/AlpaZZ/office-agent-skills\
https://github.com/openai/plugins
