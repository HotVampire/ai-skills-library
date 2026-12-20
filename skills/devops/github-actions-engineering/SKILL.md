---
name: github-actions-engineering
description: Designs, reviews and troubleshoots GitHub Actions workflows, including triggers, permissions, runners, reusable workflows, caches, artifacts, environments and secure release automation. Use when automating repository checks or CI/CD on GitHub.
license: Internal
compatibility: Portable Agent Skills package. Requires GitHub Actions; local validation tools such as actionlint or zizmor are optional and must be detected before use.
metadata:
  id: github-actions-engineering
  kind: skill
  category: devops
  subcategory: github-actions
  display_name: Инженерия GitHub Actions
  summary: Безопасное проектирование, аудит и сопровождение CI/CD workflow GitHub Actions.
  source_type: internal
  source_url: ""
  upstream_repository: ""
  status: draft
  tier: unassessed
  rating: ""
  rating_rationale: ""
  priority: high
  pricing: local-free
  last_checked: ""
  last_activity: ""
  github_stars: ""
  github_forks: ""
  compatibility_matrix: '{"agent_skills":"supported","chatgpt_native":"manual-loading","chatgpt_connector":"optional","mcp_client":"not-applicable","external_runtime":"optional","local_gui_cli":"optional"}'
  security_review_status: not_reviewed
  security_risk_level: high
  tags: '["github-actions","ci","cd","workflow-security","automation"]'
  evidence: '[]'
---

# Инженерия GitHub Actions

## Назначение
Создавать минимальные и безопасные workflow, которые автоматически проверяют и сопровождают проект, не получая избыточных permissions и не публикуя изменения без явной политики.

## Когда использовать
- Разработка или аудит файлов .github/workflows/*.yml.
- CI для tests, lint, type checks, build и security checks.
- Управление artifacts, caches, environments, concurrency и reusable workflows.
- Подготовка защищённого release/deploy pipeline.

## Когда не использовать
- Для локального Git branching/merging — Git Version Control.
- Для настройки repository-level rulesets и ролей — GitHub Repository Management.
- Для неизвестной сторонней Action, код которой не исследован.

## Входные данные
Цель workflow, события-триггеры, runtime/OS, минимальные permissions, секреты/окружения, условия branch protection и способ ручного запуска.

## Процесс
1. Определи необходимое событие (pull_request, push, workflow_dispatch, schedule, release) и narrow path filters. Избегай дублирующих workflow.
2. Установи permissions явно. По умолчанию используй contents: read; повышай только отдельным job и только для документированной операции.
3. Проверяй каждую внешнюю Action: canonical repository, текущий release, security advisories, исходники и permissions. Предпочитай полный commit SHA; mutable tags — только осознанно с явным пояснением.
4. Не запускай непроверенный fork code в привилегированном контексте. Особое внимание к pull_request_target, workflow_run, checkout credentials, caches и artifacts.
5. Не передавай secrets в untrusted code, pull request from forks, logs или shell arguments. Для облачных deploy предпочтительнее ограниченный OIDC flow вместо долгоживущего ключа, когда это поддерживается.
6. Ограничивай GITHUB_TOKEN, third-party actions и shell commands принципом least privilege.
7. Разделяй jobs: read-only checks, security scans, deploy/release. Сильные permissions выдавай только job, которому они нужны.
8. Для cache используй корректные keys и не допускай передачи недоверенного кеша в привилегированный workflow. Для concurrency задавай понятную группу и политику отмены.
9. Публикация, push, package release и deployment должны быть защищены environment approval/branch rules и явной политикой проекта.
10. Валидируй YAML и workflow static analysis, запускай tests. Если actionlint/zizmor недоступны, фиксируй ограничение и не называй такую проверку pass.
11. Проверь workflow в контексте GitHub event: github.event и PR title/body/branch names могут содержать недоверенный ввод; безопасно передавай значения через env и quoted arguments, не строй shell code через interpolation.
12. Зафиксируй, какие workflows работают автоматически и какие требуют manual dispatch/approval.

## Используемые инструменты
GitHub Actions, actionlint, zizmor, GitHub workflow syntax validation, local YAML parser, GitHub API. Устанавливай/подключай дополнительные средства только после проверки лицензии, происхождения, требований и разрешения.

## Результат
Workflow diagram/description, YAML, permissions matrix, security findings, validation logs, triggers and approval requirements.

## Контроль качества
- YAML валиден.
- Permissions минимальны и заданы явно.
- Actions pinned to verified full commit SHAs, если это возможно.
- No secrets in logs or untrusted PR contexts.
- Разделены проверка и публикация.
- Все triggers и side effects документированы.

## Ограничения и безопасность
GitHub Actions выполняет код в контексте репозитория и может получить secrets/token. Не добавляй автоматический commit/push/deploy, если пользователь или owner явно не подтвердил этот процесс. Не используй pull_request_target для запуска непроверенного PR-кода. Не отключай проверки ради зелёного статуса.

## Примеры
**Правильно:** workflow для pull_request с contents: read, actions pinned на полный SHA, tests и без write side effects.

**Неправильно:** permissions: write-all, checkout untrusted PR в pull_request_target и автоматический git push.

## Источники
- GitHub Actions docs: https://docs.github.com/en/actions
- Secure use reference: https://docs.github.com/en/actions/reference/security/secure-use
- Workflow syntax: https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax
- Actionlint: https://github.com/rhysd/actionlint
- Zizmor: https://zizmor.sh/
