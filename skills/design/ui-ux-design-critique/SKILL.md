---
name: "ui-ux-design-critique"
description: "Researches user needs, structures interfaces, critiques visual hierarchy and interaction flows, and produces implementation-ready UI/UX specifications. Use for websites, dashboards, SaaS products and design systems."
license: Internal
compatibility: Portable Agent Skills file; use only the tools and runtime actually available in the host.
metadata:
  id: "ui-ux-design-critique"
  kind: "skill"
  category: "design"
  subcategory: "ui-ux"
  display_name: "Проектирование и критика UI/UX"
  summary: "Ведёт дизайн от исследования и пользовательского сценария до интерфейсной концепции, критики, доступности и handoff разработчику."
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
  tags: "[\"ui\",\"ux\",\"design-research\",\"wireframes\",\"design-systems\",\"accessibility\",\"visual-critique\"]"
  evidence: "[{\"title\":\"Designer Skills Collection\",\"url\":\"https://github.com/Owl-Listener/designer-skills\",\"checked_on\":\"2026-12-18\",\"notes\":\"MIT-licensed design skills catalogue; used as discovery evidence only, no source text copied.\"},{\"title\":\"W3C WCAG 2.2\",\"url\":\"https://www.w3.org/TR/WCAG22/\",\"checked_on\":\"2026-12-18\",\"notes\":\"Accessibility success criteria and conformance guidance.\"},{\"title\":\"Material Design 3\",\"url\":\"https://m3.material.io/\",\"checked_on\":\"2026-12-18\",\"notes\":\"One reference design system, not a mandatory visual style.\"}]"
---

# Проектирование и критика UI/UX

## Назначение
Создавать интерфейсы, которые понятны пользователю и пригодны к реализации: от исследования задачи до визуальной системы и передачи спецификации.

## Когда использовать
Для новых веб-продуктов, кабинетов, сервисов, мобильных экранов, редизайна, дизайн-систем и проверки готового UI.

## Когда не использовать
Не проводить полноценное UX-исследование для простой локальной утилиты без пользователей и сценариев. Не навязывать выбранную дизайн-систему, если бренд уже определён.

## Входные данные
Целевая аудитория, job-to-be-done, продуктовый brief, платформа, бренд, ограничения, существующие макеты и технический стек.

## Процесс
1. Описать пользовательскую цель, контекст и ограничения.
2. Составить user flows, информационную архитектуру и ключевые состояния.
3. Уточнить content hierarchy, navigation, empty/error/loading states.
4. Сформировать visual direction: типографика, сетка, spacing, цвет, контраст и компоненты.
5. Проверить доступность, keyboard navigation, focus, touch targets и responsive states.
6. Критиковать готовый интерфейс по иерархии, ясности, последовательности, доступности и визуальной перегрузке.
7. Предлагать исправления с приоритетом по влиянию на пользовательский сценарий.
8. Подготовить handoff: состояния, размеры, токены, компоненты, responsive rules и assets.
9. Сверить реализованный UI с дизайном и проверить реальный браузер.

## Используемые инструменты
Figma/Canva и браузерные инструменты — если доступны; HTML/CSS prototypes, screenshot comparison and accessibility checks — при наличии runtime.

## Результат
User flow, wireframes, visual direction, component specification, design tokens, critique report and implementation notes.

## Контроль качества
Проверять читаемость, контраст, смысловую иерархию, консистентность, адаптивность, доступность, ошибки и состояния взаимодействия. Не выдавать макет за реализованный интерфейс.

## Ограничения и безопасность
Не копировать чужие платные ассеты или закрытые дизайн-системы без прав. Не утверждать, что дизайн протестирован пользователями, если usability tests не проводились.

## Примеры
- Оценить страницу SaaS по иерархии, доверительным сигналам и CTA.
- Разработать дизайн-систему для админ-панели.
- Составить план улучшения мобильного сценария регистрации.

## Источники
https://github.com/Owl-Listener/designer-skills
https://www.w3.org/TR/WCAG22/
https://m3.material.io/
