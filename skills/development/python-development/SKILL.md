---
name: "python-development"
description: "Designs, implements, debugs and tests maintainable Python code, including scripts, packages, APIs, asynchronous tasks and data workflows. Use when a task involves an existing or new Python codebase."
license: Internal
compatibility: Portable Agent Skills file; use only the tools and runtime actually available in the host.
metadata:
  id: "python-development"
  kind: "skill"
  category: "development"
  subcategory: "python"
  display_name: "Разработка и сопровождение Python-проектов"
  summary: "Практический цикл Python-разработки: архитектура, типизация, ошибки, тесты, зависимости, API и безопасная работа с данными."
  source_type: "internal"
  source_url: ""
  upstream_repository: ""
  status: "draft"
  tier: "unassessed"
  rating: ""
  rating_rationale: "Внутренняя методика; практическая проверка на реальных задачах ещё не завершена."
  priority: "high"
  pricing: "free"
  last_checked: "2026-12-18"
  last_activity: ""
  github_stars: ""
  github_forks: ""
  compatibility_matrix: "{\"agent_skills\":\"supported\",\"chatgpt_native\":\"manual-loading\",\"chatgpt_connector\":\"unknown\",\"mcp_client\":\"optional\",\"external_runtime\":\"optional\",\"local_gui_cli\":\"optional\"}"
  security_review_status: "partial"
  security_risk_level: "medium"
  tags: "[\"python\",\"pytest\",\"typing\",\"asyncio\",\"fastapi\",\"debugging\",\"packaging\"]"
  evidence: "[{\"title\":\"Python documentation\",\"url\":\"https://docs.python.org/3/\",\"checked_on\":\"2026-12-18\",\"notes\":\"Primary language and standard-library reference.\"},{\"title\":\"pytest documentation\",\"url\":\"https://docs.pytest.org/en/stable/\",\"checked_on\":\"2026-12-18\",\"notes\":\"Test discovery, fixtures, parametrization and assertions.\"},{\"title\":\"FastAPI documentation\",\"url\":\"https://fastapi.tiangolo.com/\",\"checked_on\":\"2026-12-18\",\"notes\":\"One framework reference for typed API development; not a mandatory stack.\"}]"
---

# Разработка и сопровождение Python-проектов

## Назначение
Помогает выполнять инженерные задачи на Python с упором на читаемость, корректность, поддержку и проверяемый результат.

## Когда использовать
Для скриптов, автоматизации, парсинга, API, backend, ботов, библиотек, асинхронных задач, работы с файлами и небольших data workflows.

## Когда не использовать
Не выбирать Python автоматически, если существующий проект использует другой стек или задача лучше решается средствами уже установленной программы.

## Входные данные
ТЗ, существующий репозиторий, версия Python, зависимости, целевое окружение, формат входных данных и критерии приёмки.

## Процесс
1. Проверить локальные инструкции, версию Python, виртуальное окружение и lock-файлы.
2. Изучить существующий код, точки входа, конфигурацию, тесты и зависимости.
3. Разделить доменную логику, I/O, конфигурацию и интеграции.
4. Использовать type hints, dataclasses/Pydantic по необходимости, стандартные исключения и ясные контракты.
5. Для I/O и сетевых вызовов добавить таймауты, обработку ошибок, retries только для безопасных идемпотентных операций.
6. Для async использовать asyncio только при реальной необходимости конкурентного I/O; не смешивать sync/async без контроля.
7. Зафиксировать версии зависимостей и не добавлять package только ради одной тривиальной функции.
8. Добавить unit tests, интеграционные тесты для внешних границ и тесты ошибок/пустых данных.
9. Запустить lint/typecheck/tests, проверить совместимость с целевой версией Python и просмотреть diff.

## Используемые инструменты
Python standard library, pytest, type checker, linter, FastAPI/Django/Flask только по требованиям проекта, package managers и Git.

## Результат
Работающий код, тесты, инструкции запуска, список зависимостей и отчёт о проверках.

## Контроль качества
Проверять граничные случаи, кодировку, пути, время, timezone, пустые значения, типы данных, обработку исключений и повторные вызовы. Не подменять отсутствие внешнего сервиса моками без пометки.

## Ограничения и безопасность
Не использовать eval/exec для недоверенного ввода. Не выводить секреты в logs. Не загружать данные пользователя в облако без разрешения. Не выполнять удалённые скрипты установки вслепую.

## Примеры
- Написать скрипт пакетной обработки DOCX с dry-run режимом.
- Реализовать FastAPI endpoint с Pydantic schema и pytest.
- Исправить асинхронный обработчик, сохранив интерфейсы существующего проекта.

## Источники
https://docs.python.org/3/
https://docs.pytest.org/en/stable/
https://fastapi.tiangolo.com/
