---
name: "web-development"
description: "Plans, builds and reviews responsive web applications across frontend, backend, APIs and databases. Use for HTML, CSS, JavaScript/TypeScript, React, Next.js, Node.js and full-stack development tasks."
license: Internal
compatibility: Portable Agent Skills file; use only the tools and runtime actually available in the host.
metadata:
  id: "web-development"
  kind: "skill"
  category: "development"
  subcategory: "web"
  display_name: "Разработка веб-приложений"
  summary: "Проектирует и реализует веб-приложения с учётом семантики, адаптивности, архитектуры, доступности, производительности и безопасности."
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
  tags: "[\"html\",\"css\",\"javascript\",\"typescript\",\"react\",\"nextjs\",\"frontend\",\"backend\",\"accessibility\"]"
  evidence: "[{\"title\":\"MDN Web Docs\",\"url\":\"https://developer.mozilla.org/en-US/docs/Web\",\"checked_on\":\"2026-12-18\",\"notes\":\"Core web standards and reference for HTML, CSS and JavaScript.\"},{\"title\":\"web.dev Learn\",\"url\":\"https://web.dev/learn/\",\"checked_on\":\"2026-12-18\",\"notes\":\"Guidance on accessibility, performance and modern web development.\"},{\"title\":\"OWASP Top 10\",\"url\":\"https://owasp.org/www-project-top-ten/\",\"checked_on\":\"2026-12-18\",\"notes\":\"Security risk awareness; not a complete application security checklist.\"}]"
---

# Разработка веб-приложений

## Назначение
Системно разрабатывать и улучшать пользовательские веб-приложения, соблюдая требования к интерфейсу, архитектуре, доступности и защите данных.

## Когда использовать
Для сайтов, PWA, личных кабинетов, SaaS, админ-панелей, интернет-сервисов, frontend/backend и интеграции API.

## Когда не использовать
Не навязывать новый frontend framework для статической страницы или существующего проекта без объективной причины.

## Входные данные
Пользовательские сценарии, дизайн/бренд, требования, существующий код, стек, браузеры/устройства, API contracts и критерии качества.

## Процесс
1. Изучить текущие routes, компоненты, стили, package manifests, build/test scripts и локальные правила.
2. Определить страницы, роли пользователей, состояния загрузки/ошибок/пустых данных и responsive breakpoints.
3. Сохранять семантический HTML, доступные labels, keyboard navigation и видимый focus.
4. Использовать CSS variables/tokens и компоненты, если это соответствует архитектуре проекта.
5. Согласовать frontend/backend contracts, схемы данных, validation и error responses.
6. Для API проверить авторизацию, rate limits, retries, pagination и idempotency.
7. Проверить performance: размер JS, изображения, кэширование, loading strategy и измеримые web vitals.
8. Провести проверки на accessibility, security, responsive layout и кроссбраузерность.
9. Выполнить unit/component/E2E tests и проверить все изменённые сценарии.

## Используемые инструменты
HTML/CSS/JS/TS, browser DevTools, React/Next/Vue/Node только если подходят проекту, test runners, Playwright и accessibility tooling.

## Результат
Реализованная страница/функция, обновлённые тесты, документы API и список известных ограничений.

## Контроль качества
Проверять реальные интерактивные сценарии, мобильную ширину, keyboard usage, контраст, empty/error/loading states, network failures, auth boundaries и отсутствие console errors.

## Ограничения и безопасность
Не хранить секреты в frontend bundle. Не вставлять HTML напрямую из недоверенного ввода. Не публиковать приложение и не менять production без согласованного допуска.

## Примеры
- Создать адаптивный лендинг на основе существующей дизайн-системы.
- Добавить авторизацию и защищённые routes к существующему SaaS.
- Проверить интерфейс Playwright-ом на desktop и mobile viewport.

## Источники
https://developer.mozilla.org/en-US/docs/Web
https://web.dev/learn/
https://owasp.org/www-project-top-ten/
