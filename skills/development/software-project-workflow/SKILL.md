---
name: software-project-workflow
description: Safely inspects, edits, tests and documents an existing software repository while preserving its architecture and user changes. Use for Python, web applications, APIs, bots, GitHub projects and deployment preparation.
license: Internal
compatibility: Portable Agent Skills file; requires a host with filesystem and terminal tools for repository operations.
metadata:
  id: software-project-workflow
  kind: skill
  category: development
  subcategory: software-engineering
  display_name: Работа с существующим программным репозиторием
  summary: Безопасно исследует, изменяет, тестирует, документирует и фиксирует программный проект без ненужных переписываний.
  source_type: internal
  source_url: ""
  upstream_repository: ""
  status: draft
  tier: unassessed
  rating: ""
  rating_rationale: Внутренняя методика; требуется проверка на нескольких реальных репозиториях.
  priority: high
  pricing: free
  last_checked: "2026-12-18"
  last_activity: ""
  github_stars: ""
  github_forks: ""
  compatibility_matrix: '{"agent_skills":"supported","chatgpt_native":"manual-loading","chatgpt_connector":"partial","mcp_client":"optional","external_runtime":"recommended","local_gui_cli":"recommended"}'
  security_review_status: reviewed
  security_risk_level: medium
  tags: '["git","github","python","web","code-review","testing","automation"]'
  evidence: '[{"title":"Project brief and recurring software development requirements","url":null,"checked_on":"2026-12-18","notes":"Emphasizes repository inspection, minimal diffs, traceable tests and preserving user changes."}]'
---

# Работа с существующим программным репозиторием

## Назначение
Безопасно вносить изменения в существующий проект и подтверждать их результат тестами, не переписывая лишние компоненты.

## Когда использовать
Используй для Python/Web-проектов, API, ботов, SaaS, GitHub Actions, исправления ошибок, рефакторинга, подготовки релиза и анализа кодовой базы.

## Когда не использовать
Не используй полный процесс для объяснения отдельной функции, небольшого фрагмента кода или изолированного примера без существующего репозитория.

## Входные данные
Путь к проекту или repository URL, пользовательское задание, локальные инструкции, состояние Git, доступный runtime и критерии приёмки.

## Процесс
1. Прочитать README, CONTRIBUTING, AGENTS.md и инструкции конкретных подпроектов.
2. Проверить ветку, git status, последние коммиты и remote. Не трогать незакоммиченные правки пользователя.
3. Изучить структуру, стек, зависимости, тесты, конфигурацию и deployment.
4. Сформировать минимальный diff и согласовать только блокирующие допущения.
5. Реализовать узкую задачу в стиле проекта.
6. Добавить/обновить тесты и документацию по необходимости.
7. Запустить доступные lint, typecheck, unit, integration и smoke tests.
8. Проверить diff, секреты, статусы и фактическую работоспособность.
9. Подготовить понятный отчёт. Commit/push выполнять только в пределах пользовательского разрешения.

## Используемые инструменты
Git, Python/Node/.NET runtime, IDE, Desktop Commander, GitHub connector, тестовые фреймворки и CI — только если они реально подключены и разрешены.

## Результат
Проверяемый diff, изменённые файлы, тесты, документация и отчёт: что сделано, какие команды выполнены, какие проверки прошли и что осталось непроверенным.

## Контроль качества
- Сохранять локальные пользовательские изменения и архитектуру.
- Не добавлять зависимости без обоснования.
- Не оставлять секреты, временные файлы и отладочный код.
- Не считать компиляцию доказательством всех пользовательских сценариев.
- Отмечать непроведённые проверки как not_run.

## Ограничения и безопасность
Не запускать неизвестные install scripts или удалённые команды до просмотра. Не включать токены и cookies в Git. Изменения production, деплой, публичные релизы и необратимые действия требуют отдельного допуска.

## Примеры
- Исправить дефект в FastAPI или React-проекте, сохранив структуру.
- Добавить тесты и документацию к существующему VK-боту.
- Проверить, что локальная ветка не отстаёт от origin/main, прежде чем редактировать.

## Источники
Внутренняя методика, основанная на повторяющихся проектных сценариях и требованиях к Git workflow.
