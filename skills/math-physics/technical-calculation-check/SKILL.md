---
name: "technical-calculation-check"
description: "Solves and verifies mathematical, physics and engineering calculations with explicit units, assumptions, formulas and independent checks. Use for electrical engineering, mechanics, lab work, numerical methods and technical reports."
license: Internal
compatibility: Portable Agent Skills file; host must provide tools/runtime required by the task.
metadata:
  id: "technical-calculation-check"
  kind: "skill"
  category: "math-physics"
  subcategory: "engineering"
  display_name: "Технические расчёты и независимая проверка"
  summary: "Решает и независимо проверяет математические и технические расчёты с размерностями, исходными данными, допущениями и контролем округления."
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
  tags: "[\"mathematics\",\"physics\",\"electrical-engineering\",\"sympy\",\"numpy\",\"scipy\",\"dimensional-analysis\",\"lab-work\"]"
  evidence: "[{\"title\":\"SymPy documentation\",\"url\":\"https://docs.sympy.org/latest/index.html\",\"checked_on\":\"2026-12-18\",\"notes\":\"Symbolic algebra, equation solving, units and exact expressions.\"},{\"title\":\"NumPy documentation\",\"url\":\"https://numpy.org/doc/stable/\",\"checked_on\":\"2026-12-18\",\"notes\":\"Array-based numerical computation and linear algebra.\"},{\"title\":\"SciPy documentation\",\"url\":\"https://docs.scipy.org/doc/scipy/\",\"checked_on\":\"2026-12-18\",\"notes\":\"Numerical algorithms, optimization, integration and signal processing.\"}]"
---

# Технические расчёты и независимая проверка

## Назначение
Выполнять математические и инженерные вычисления так, чтобы результат можно было воспроизвести, проверить и включить в учебную или техническую документацию.

## Когда использовать
Для физики, электротехники, автоматики, механики, лабораторных работ, технических расчётов, статистики и моделирования.

## Когда не использовать
Не применять для численного ответа без исходных данных и контекста, если знак, единицы или модель невозможно определить однозначно.

## Входные данные
Полная постановка задачи, вариант, схема/рисунок, исходные значения, единицы, точность, условия, формулы методички и требуемый вид результата.

## Процесс
1. Переписать условие и определить неизвестные величины.
2. Перевести все входные значения в согласованную систему единиц.
3. Определить sign convention, направления токов/сил и координатную систему.
4. Выбрать формулы и модель из условия/методички; не подменять модель более удобной.
5. Сначала выполнить символическое или аналитическое решение, если это возможно.
6. При численном решении проверить точность алгоритма, начальные условия и устойчивость.
7. Использовать размерностный анализ для проверки каждого выражения.
8. Повторить расчёт независимым способом или контрольной оценкой.
9. Проверить граничные значения, знак, округление и значащие цифры.
10. Подготовить таблицы и графики с правильными единицами и подписями.
11. Сверить окончательные результаты с методичкой и исходными экспериментальными данными.

## Используемые инструменты
SymPy, NumPy, SciPy, Python, Excel и визуализация — только при наличии и применимости. Ручной контрольный расчёт используется там, где он возможен.

## Результат
Пошаговое решение, таблица исходных данных, формулы, промежуточные значения, контрольная проверка, единицы и заключение.

## Контроль качества
Проверять размерности, начальные/граничные условия, знак, область определения, точность, округление и независимый контроль. Нельзя объявлять экспериментальную величину вычисленной, если она должна быть измерена.

## Ограничения и безопасность
Не подменять неизвестные исходные данные допущениями без явной маркировки. Не выдавать иллюстративный расчёт за фактический эксперимент. Технические решения, влияющие на безопасность оборудования, требуют проверки компетентным специалистом.

## Примеры
- Проверить расчёт электрической цепи с корректным направлением токов.
- Рассчитать значения для каждого положения механизма отдельно.
- Сверить численное решение уравнения с аналитической оценкой.

## Источники
https://docs.sympy.org/latest/index.html
https://numpy.org/doc/stable/
https://docs.scipy.org/doc/scipy/
