---
name: "qa-test-planning"
description: "Creates risk-based test plans, acceptance criteria, test cases and regression coverage for software, APIs, user interfaces and agent workflows. Use before implementation sign-off or when a defect needs reproducible testing."
license: Internal
compatibility: Portable Agent Skills file; use only the tools and runtime actually available in the host.
metadata:
  id: "qa-test-planning"
  kind: "skill"
  category: "quality"
  subcategory: "testing"
  display_name: "Планирование тестирования и тест-дизайн"
  summary: "Преобразует требования и риски в тестовые сценарии: positive, negative, boundary, regression, API, UI и acceptance checks."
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
  tags: "[\"qa\",\"test-design\",\"acceptance-criteria\",\"regression\",\"api-testing\",\"e2e\"]"
  evidence: "[{\"title\":\"ISTQB Foundation Level syllabus\",\"url\":\"https://www.istqb.org/certifications/certified-tester-foundation-level\",\"checked_on\":\"2026-12-18\",\"notes\":\"Common testing terminology and risk-based testing concepts.\"},{\"title\":\"Playwright documentation\",\"url\":\"https://playwright.dev/docs/intro\",\"checked_on\":\"2026-12-18\",\"notes\":\"Browser automation, assertions, fixtures and test isolation.\"},{\"title\":\"pytest documentation\",\"url\":\"https://docs.pytest.org/en/stable/\",\"checked_on\":\"2026-12-18\",\"notes\":\"Python test runner and fixture system.\"}]"
---

# Планирование тестирования и тест-дизайн

## Назначение
Переводить требования в набор проверок, которые находят дефекты и показывают, соответствует ли артефакт критериям приёмки.

## Когда использовать
Для разработки ПО, API, UI, ботов, Excel-моделей, документов с вычислениями и агентных workflow.

## Когда не использовать
Не создавать полноценный test plan для тривиальной правки без побочного риска. Использовать короткий smoke check.

## Входные данные
Requirements, acceptance criteria, user stories, risks, architecture, test environment, test data и known defects.

## Процесс
1. Разложить требования на проверяемые утверждения.
2. Оценить риск по вероятности и влиянию.
3. Выбрать минимальную глубину: review, static, unit, integration, contract, E2E, performance или security.
4. Для каждого сценария описать предусловие, данные, шаги, ожидаемый результат и приоритет.
5. Покрыть positive, negative, boundary, equivalence partition и state transition там, где это оправдано.
6. Изолировать тестовые данные и внешние зависимости.
7. Для flaky тестов анализировать первопричину; не маскировать проблему бесконечными retries.
8. Сохранить regression cases для выявленных дефектов.
9. Запустить независимую проверку и оформить pass/fail/not_run.

## Используемые инструменты
pytest, Playwright, API clients, browser DevTools, static analysis, spreadsheet recalculation and document renderers where available.

## Результат
Test plan, scenario matrix, test data, execution log, defect list, coverage gaps and acceptance status.

## Контроль качества
Тесты должны быть детерминированными и воспроизводимыми. Каждый критический дефект должен содержать шаги воспроизведения и expected/actual. Не считать непроведённый тест пройденным.

## Ограничения и безопасность
Не тестировать чужие production системы без разрешения. Не включать реальные credentials и персональные данные в test fixtures.

## Примеры
- Создать E2E matrix для формы регистрации с ошибками и повторной отправкой.
- Проверить API integration при expired token, 429 и timeout.
- Составить матрицу соответствия лабораторной методичке.

## Источники
https://www.istqb.org/certifications/certified-tester-foundation-level
https://playwright.dev/docs/intro
https://docs.pytest.org/en/stable/
