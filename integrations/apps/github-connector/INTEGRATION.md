---
id: github-connector
name: GitHub Connected App
kind: integration
integration_type: github-api-connector
category: development
summary: Позволяет читать и изменять разрешённые GitHub-репозитории, управлять файлами и объектами Git.
source_url: https://docs.github.com/en/rest
status: verified
verification_scope: authenticated_profile_read_and_repository_listing_in_current_session
tier: unassessed
rating: null
license: unknown
pricing: unknown
last_checked: "2026-12-18"
last_activity: null
github:
  stars: null
  forks: null
compatibility:
  chatgpt_native: connector
  chatgpt_connector: supported
  mcp_client: not-applicable
  external_runtime: not-applicable
security:
  permissions: [authenticated_github_account,_repository_scoped_read_write_permissions]
  review_status: partial
  risk_level: high
evidence:
  - title: GitHub REST API documentation
    url: https://docs.github.com/en/rest
    checked_on: "2026-12-18"
    notes: Подключённый аккаунт HotVampire был прочитан; список репозиториев и права на существующие репозитории проверены. Repository creation был выполнен через TinyFish, а не через этот коннектор.
---

# GitHub Connected App

## Назначение
Интеграция для GitHub API: просмотр репозиториев и выполнение разрешённых операций с Issues, Pull Requests, refs, commits, trees и файлами.

## Фактически проверено
- чтение аутентифицированного профиля;
- список собственных репозиториев;
- проверка прав администратора на доступных репозиториях.

## Важное ограничение
В доступном наборе API-инструментов не обнаружена операция создания нового репозитория. Создание репозитория в этом проекте выполнено через браузерную автоматизацию TinyFish. Наличие коннектора не означает полный доступ ко всем GitHub API endpoints.

## Безопасность
Проверять целевой owner/repository, branch и текущий SHA перед изменением. Для изменения refs использовать expected SHA, если доступно. Не включать секреты в commits.
