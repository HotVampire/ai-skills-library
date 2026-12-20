---
id: tinyfish-browser
name: TinyFish Browser Automation
kind: integration
integration_type: browser-automation
category: web-automation
summary: Выполняет пользовательские действия в браузере и автоматизацию веб-сценариев с использованием сохранённого входа, если он доступен.
source_url: https://tinyfish.ai/
status: verified
verification_scope: signed_in_github_repository_creation_in_current_session
tier: unassessed
rating: null
license: unknown
pricing: usage_based_unknown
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
  permissions: [browser_session, websites_accessed_for_user_task]
  review_status: partial
  risk_level: high
evidence:
  - title: TinyFish browser automation result
    url: https://tinyfish.ai/
    checked_on: "2026-12-18"
    notes: В текущей сессии выполнено создание приватного репозитория ai-skills-library в аккаунте пользователя; сохранённый вход на GitHub был доступен после подключения.
---

# TinyFish Browser Automation

## Назначение
Выполнение веб-сценариев, где требуется навигация, нажатия, формы или работа с авторизованным сайтом.

## Фактически проверено
Создание приватного репозитория HotVampire/ai-skills-library на GitHub. Результат подтвердил URL, приватную видимость и ветку main.

## Ограничения
Зависит от состояния browser context, актуальности авторизации и лимитов/кошелька провайдера. Автоматизация должна выполнять только конкретное действие, указанное пользователем.

## Безопасность
Перед действиями с аккаунтом проверять цель и масштаб операции. Не извлекать и не раскрывать cookies или пароли. Публичная публикация, удаление и чувствительные изменения должны выполняться только при наличии соответствующего запроса.
