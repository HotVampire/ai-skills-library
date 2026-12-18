---
id: software-project-workflow
name: Работа с существующим программным репозиторием
kind: skill
category: development
subcategory: software-engineering
summary: Безопасно исследует, изменяет, тестирует, документирует и фиксирует программный проект без ненужных переписываний.
source_type: internal
source_url: null
upstream_repository: null
status: draft
tier: unassessed
rating: null
rating_rationale: Внутренняя методика; требуется проверка на нескольких реальных репозиториях.
priority: high
license: internal
pricing: free
last_checked: "2026-12-18"
last_activity: null
github:
  stars: null
  forks: null
compatibility:
  agent_skills: unknown
  chatgpt_native: partial
  chatgpt_connector: partial
  mcp_client: optional
  external_runtime: recommended
  local_gui_cli: recommended
security:
  review_status: reviewed
  risk_level: medium
tags: [git, github, python, web, code-review, testing, automation]
evidence:
  - title: Исходные требования пользователя и повторяющиеся задачи разработки
    url: null
    checked_on: "2026-12-18"
    notes: Методика учитывает сохранение структуры, точное следование ТЗ и реальный запуск тестов.
---

# Работа с существующим программным репозиторием

## Перед изменениями
1. Прочитать README, CONTRIBUTING, AGENTS.md и локальные инструкции.
2. Проверить git status, ветку, последние коммиты и незакоммиченные изменения.
3. Изучить дерево проекта, стек, зависимости, тесты, конфигурацию и deployment.
4. Не перезаписывать пользовательские изменения и не удалять неизвестные файлы.

## Реализация
1. Перевести задачу в небольшой проверяемый diff.
2. Сохранить стиль, архитектуру и существующие соглашения проекта.
3. Не добавлять зависимости без обоснования.
4. Не оставлять AI-комментарии, отладочные файлы, секреты и временные артефакты.
5. Обновить документацию и тесты по необходимости.

## Проверка
- выполнить доступные lint, typecheck, unit и integration tests;
- воспроизвести исходную проблему;
- проверить ключевые сценарии и регрессии;
- просмотреть diff и состояние Git;
- фиксировать непроведённые проверки как not_run.

## Git
Использовать осмысленные commits, не включать секреты и локальные настройки. Перед push проверить remote, branch и состав коммита. Силовые push и переписывание истории требуют отдельного обоснования и подтверждения.

## Отчёт
Перечислить созданные/изменённые файлы, суть изменений, команды проверки и их реальные результаты, остаточные риски.
