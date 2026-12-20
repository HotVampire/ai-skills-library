---
name: "financial-modeling"
description: "Builds transparent personal or business financial models from supplied income, expenses, debts and assumptions. Use for budgets, cash flow, debt schedules, SaaS unit economics and scenario comparisons."
license: Internal
compatibility: Portable Agent Skills file; host must provide tools/runtime required by the task.
metadata:
  id: "financial-modeling"
  kind: "skill"
  category: "personal-finance"
  subcategory: "planning"
  display_name: "Финансовое моделирование и денежные потоки"
  summary: "Строит прозрачные финансовые модели, бюджеты, cash flow, долговые графики, unit economics и сценарии, отделяя факты от допущений."
  source_type: "internal"
  source_url: ""
  upstream_repository: ""
  status: "draft"
  tier: "unassessed"
  rating: ""
  rating_rationale: "Внутренняя методика; практическая оценка ещё не проводилась."
  priority: "high"
  pricing: "free"
  last_checked: "2026-12-18"
  last_activity: ""
  github_stars: ""
  github_forks: ""
  compatibility_matrix: "{\"agent_skills\":\"supported\",\"chatgpt_native\":\"manual-loading\",\"chatgpt_connector\":\"unknown\",\"mcp_client\":\"optional\",\"external_runtime\":\"optional\",\"local_gui_cli\":\"optional\"}"
  security_review_status: "reviewed"
  security_risk_level: "medium"
  tags: "[\"finance\",\"cashflow\",\"budgeting\",\"debt\",\"unit-economics\",\"excel\",\"sensitivity-analysis\"]"
  evidence: "[{\"title\":\"Microsoft Excel documentation\",\"url\":\"https://support.microsoft.com/excel\",\"checked_on\":\"2026-12-18\",\"notes\":\"Spreadsheet functions and model calculation environment.\"},{\"title\":\"OpenPyXL documentation\",\"url\":\"https://openpyxl.readthedocs.io/\",\"checked_on\":\"2026-12-18\",\"notes\":\"Python interface for workbook generation and inspection.\"},{\"title\":\"Internal project brief\",\"url\":null,\"checked_on\":\"2026-12-18\",\"notes\":\"Requires realistic budgets, explicit assumptions, debt planning and scenario analysis.\"}]"
---

# Финансовое моделирование и денежные потоки

## Назначение
Создавать проверяемые модели финансовых потоков для личного бюджета и небольших бизнес-проектов.

## Когда использовать
Для бюджета, доходов и расходов, долгов, накоплений, денежных резервов, SaaS unit economics, сценариев выручки и планирования расходов.

## Когда не использовать
Не использовать для исполнения транзакций, трейдинга или гарантирования доходности. Не строить модель без исходных данных, если пользователь просит фактический прогноз.

## Входные данные
Период, доходы и даты поступлений, постоянные/переменные расходы, долги и графики платежей, цели, комиссии/налоги и отдельный список допущений.

## Процесс
1. Согласовать цель модели, временной горизонт и единицы измерения.
2. Разделить подтверждённые данные, ожидания и сценарные допущения.
3. Составить таблицу фактов с источником и датой.
4. Создать помесячный cash flow с opening balance, inflows, outflows и closing balance.
5. Отдельно моделировать debt schedule: начальный остаток, ставка, платеж, проценты, principal и конечный остаток.
6. Для бизнеса рассчитать gross margin, contribution margin, CAC/LTV assumptions, churn, break-even и инфраструктурные расходы.
7. Построить conservative/base/optimistic scenarios с явными изменяемыми параметрами.
8. Провести sensitivity analysis для ключевых переменных.
9. Проверить формулы и контрольные суммы независимо, включая отрицательные остатки, границы периода и округление.
10. Описать, какие входные данные сильнее всего влияют на результат.

## Используемые инструменты
Excel, OpenPyXL, Python, калькулятор и источники тарифов/ставок. Инструменты подбираются по фактической доступности.

## Результат
Финансовая модель с отделёнными inputs/assumptions/calculations, сводкой cash flow, сценариями, графиками и протоколом проверки.

## Контроль качества
- Баланс сходится между периодами.
- Платежи относятся к правильным датам и ставкам.
- Нет скрытых хардкодных значений в формулах.
- Формулы проверены независимым расчётом.
- Все прогнозные показатели обозначены как сценарии.
- Остаток после обязательных расходов виден пользователю.

## Ограничения и безопасность
Не совершать платежи, сделки, переводы и изменения банковских настроек. Персональные финансовые данные не копировать в общий репозиторий. Не давать гарантированных инвестиционных прогнозов и не смешивать факты с предположениями.

## Примеры
- Построить cash flow на 12 месяцев с учётом даты аванса и зарплаты.
- Сравнить досрочное погашение кредита и увеличение резервов по заданным ставкам.
- Рассчитать SaaS break-even при разных сценариях churn и ARPU.

## Источники
https://support.microsoft.com/excel
https://openpyxl.readthedocs.io/
