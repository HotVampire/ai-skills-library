---
name: "release-management"
description: "Prepares and verifies software releases with CI checks, versioning, backups, migrations, deployment steps, health checks and rollback plans. Use before publishing an application or changing a live environment."
license: Internal
compatibility: Portable Agent Skills file; use only the tools and runtime actually available in the host.
metadata:
  id: "release-management"
  kind: "skill"
  category: "devops"
  subcategory: "deployment"
  display_name: "Подготовка релиза и безопасный деплой"
  summary: "Управляет подготовкой релиза и деплоя с checklist, health checks, backup, rollback, CI и минимизацией риска production изменений."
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
  tags: "[\"devops\",\"release\",\"deployment\",\"ci-cd\",\"rollback\",\"backup\",\"monitoring\"]"
  evidence: "[{\"title\":\"GitHub Actions documentation\",\"url\":\"https://docs.github.com/en/actions\",\"checked_on\":\"2026-12-18\",\"notes\":\"Build, test and deployment automation.\"},{\"title\":\"Docker Compose documentation\",\"url\":\"https://docs.docker.com/compose/\",\"checked_on\":\"2026-12-18\",\"notes\":\"Reproducible multi-container development and deployment patterns.\"},{\"title\":\"OWASP DevSecOps Guideline\",\"url\":\"https://owasp.org/www-project-devsecops-guideline/\",\"checked_on\":\"2026-12-18\",\"notes\":\"Security integration across the software delivery lifecycle.\"}]"
---

# Подготовка релиза и безопасный деплой

## Назначение
Готовить выпуск проекта так, чтобы его можно было повторить, проверить и откатить при проблемах.

## Когда использовать
Для обновления сайтов, ботов, API, Docker/VPS сервисов, БД схем, GitHub Actions и иных окружений с последствиями для пользователей.

## Когда не использовать
Не применять полный release pipeline для локальной правки без публикации или внешнего воздействия.

## Входные данные
Release scope, Git branch/tag, build artifacts, target environment, secrets policy, DB migrations, deployment access and rollback requirements.

## Процесс
1. Зафиксировать release commit, version, scope и change log.
2. Проверить чистую ветку и тесты.
3. Собрать артефакты воспроизводимым способом и закрепить версии зависимостей.
4. Проверить secrets, dependency vulnerabilities, container base images and permissions.
5. Подготовить backup, миграции и процедуру восстановления.
6. Составить deploy checklist, maintenance window и approval gate.
7. Развернуть через staged/canary or small rollout when possible.
8. Проверить health endpoints, logs, metrics, user-critical scenarios and DB connectivity.
9. При критических отклонениях выполнить документированный rollback.
10. Записать реальный результат и follow-up actions.

## Используемые инструменты
Git, GitHub Actions, Docker/Compose, SSH, deployment platform, monitoring and backup tooling — только если доступны и разрешены.

## Результат
Release checklist, version/tag, deployment notes, health-check log, backup/rollback plan and known risks.

## Контроль качества
Нельзя считать деплой успешным только по exit code. Нужны health checks и проверка пользовательских сценариев. Проверять, что миграции совместимы и backup пригоден к восстановлению.

## Ограничения и безопасность
Не изменять production, DNS, firewall, платежи или облачные ресурсы без отдельного подтверждения. Не выводить secrets в logs и не использовать случайные root credentials.

## Примеры
- Подготовить release checklist для VK-бота с PostgreSQL.
- Выпустить веб-приложение через GitHub Actions с health-check и rollback.
- Проверить Docker Compose конфигурацию до деплоя.

## Источники
https://docs.github.com/en/actions
https://docs.docker.com/compose/
https://owasp.org/www-project-devsecops-guideline/
