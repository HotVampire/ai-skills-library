---
name: "api-integration"
description: "Designs, integrates and debugs HTTP APIs, webhooks and third-party services with safe authentication, validation, retries and observability. Use for REST/GraphQL integrations and service-to-service workflows."
license: Internal
compatibility: Portable Agent Skills file; use only the tools and runtime actually available in the host.
metadata:
  id: "api-integration"
  kind: "skill"
  category: "development"
  subcategory: "integrations"
  display_name: "Проектирование и подключение API"
  summary: "Интегрирует API и webhooks через контракт, безопасную авторизацию, идемпотентность, retry policy, лимиты и диагностику."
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
  tags: "[\"api\",\"rest\",\"graphql\",\"webhooks\",\"oauth\",\"openapi\",\"rate-limits\",\"idempotency\"]"
  evidence: "[{\"title\":\"OpenAPI Specification\",\"url\":\"https://spec.openapis.org/oas/latest.html\",\"checked_on\":\"2026-12-18\",\"notes\":\"Machine-readable description of HTTP APIs.\"},{\"title\":\"OWASP API Security Top 10\",\"url\":\"https://owasp.org/API-Security/\",\"checked_on\":\"2026-12-18\",\"notes\":\"API-specific security risk categories.\"},{\"title\":\"RFC 9110 HTTP Semantics\",\"url\":\"https://www.rfc-editor.org/rfc/rfc9110\",\"checked_on\":\"2026-12-18\",\"notes\":\"HTTP method semantics, status codes and caching behaviour.\"}]"
---

# Проектирование и подключение API

## Назначение
Обеспечивать надёжный обмен данными между приложением, внешним сервисом и локальными компонентами.

## Когда использовать
Для REST/GraphQL, OAuth, webhook, платежных провайдеров, CRM, облачных сервисов, VK/Telegram/Discord API и межсервисного взаимодействия.

## Когда не использовать
Не создавать собственный API слой, если достаточно безопасной интеграции с поддерживаемым connector и пользователь не просит кодовую реализацию.

## Входные данные
Официальная API документация, версия, auth scheme, scopes, base URL, schema, rate limits, test/sandbox account и ожидаемые операции.

## Процесс
1. Найти актуальный официальный API reference, changelog и version policy.
2. Описать request/response contract, обязательные поля, коды ошибок и пагинацию.
3. Разделить credentials по окружениям; использовать минимальные scopes и секретное хранилище.
4. Проверять TLS, host allowlist и редиректы для внешних URL.
5. Валидировать запросы и ответы по schema; не доверять произвольным JSON полям.
6. Для webhook проверять подпись, timestamp, replay protection и идемпотентность события.
7. Таймауты и retries задавать по типу операции; не повторять non-idempotent write без idempotency key.
8. Учитывать rate limits, Retry-After, pagination и service quotas.
9. Логировать correlation IDs и безопасную диагностическую информацию, исключая токены и персональные данные.
10. Создать тесты success, invalid input, unauthorized, expired token, timeout, rate limit и duplicate webhook.

## Используемые инструменты
HTTP client, OpenAPI/JSON Schema, API client/Postman, test server, secret manager и traces — только если уже доступны.

## Результат
Интеграционный модуль, документированный контракт, конфигурация без секретов, тесты и runbook восстановления.

## Контроль качества
Проверять contract drift, pagination completeness, timeouts, retry storms, duplicate processing, token rotation, webhook signature and rate limit behaviour.

## Ограничения и безопасность
Не хранить API keys в Git или клиентском коде. Не логировать Authorization header. Платёжные и финансовые действия тестировать в sandbox; production операции требуют одобрения.

## Примеры
- Реализовать webhook receiver с HMAC signature и replay protection.
- Подключить внешний REST API с exponential backoff для безопасных GET.
- Описать контракт сервиса через OpenAPI и протестировать его.

## Источники
https://spec.openapis.org/oas/latest.html
https://owasp.org/API-Security/
https://www.rfc-editor.org/rfc/rfc9110
