---
name: "rubric-driven-education"
description: "Completes and reviews educational assignments against the exact methodology, variant, instructor examples and source data. Use for university labs, reports, practice diaries and technical calculations."
license: Internal
compatibility: Portable Agent Skills file; host must provide the relevant tools and permissions.
metadata:
  id: "rubric-driven-education"
  kind: "skill"
  category: "education"
  subcategory: "assessment"
  display_name: "Работа по методичке и учебному заданию"
  summary: "Обеспечивает выполнение учебной работы по методичке, варианту и образцу с независимой проверкой расчётов и запретом на выдуманные данные."
  source_type: "internal"
  source_url: ""
  upstream_repository: ""
  status: "draft"
  tier: "unassessed"
  rating: ""
  rating_rationale: "Внутренняя методика; требуется проверка на реальных задачах."
  priority: "high"
  pricing: "free"
  last_checked: "2026-12-18"
  last_activity: ""
  github_stars: ""
  github_forks: ""
  compatibility_matrix: "{\"agent_skills\":\"supported\",\"chatgpt_native\":\"manual-loading\",\"chatgpt_connector\":\"unknown\",\"mcp_client\":\"optional\",\"external_runtime\":\"not-required\",\"local_gui_cli\":\"optional\"}"
  security_review_status: "reviewed"
  security_risk_level: "low"
  tags: "[\"education\",\"rubric\",\"methodology\",\"university\",\"lab-report\",\"calculation-check\"]"
  evidence: "[{\"title\":\"Internal project brief and recurring educational workflows\",\"url\":null,\"checked_on\":\"2026-12-18\",\"notes\":\"Derived from available user projects and requirements; not a claim about a universal educational standard.\"}]"
---

# Работа по методичке и учебному заданию

## Назначение
Подготавливать учебные материалы так, чтобы каждый элемент был обоснован исходным заданием, методичкой, вариантом или примером преподавателя.

## Когда использовать
Для лабораторных работ, отчётов, практик, дневников, курсовых, технических расчётов и проверки учебных документов.

## Когда не использовать
Не применять для ответа на общий теоретический вопрос, если пользователь не просит оформлять учебную работу или соблюдать конкретную методику.

## Входные данные
Задание, номер варианта, методичка, образцы преподавателя, исходные результаты измерений, файлы и прямые замечания преподавателя.

## Процесс
1. Прочитать исходную методичку полностью в пределах relevant sections.
2. Составить список обязательных разделов, операций, формул, tags/elements и требований к оформлению.
3. Отделить исходные данные, вычисляемые значения, предположения и сведения, которых нет.
4. Сверить номер варианта и исходные экспериментальные данные.
5. Выполнить расчёты с единицами измерения и объяснить формулы.
6. Независимо перепроверить арифметику и округление.
7. Заполнить документ только там, где есть достаточные сведения.
8. Оставить пометки/поля для данных, которые необходимо получить у студента или преподавателя.
9. Проверить результат по матрице соответствия.
10. Отдельно выполнить визуальный контроль файла.

## Используемые инструменты
PDF/document reader, Word/DOCX tooling, Python/SymPy/NumPy, spreadsheet tools и Desktop Commander — в зависимости от задания и доступности.

## Результат
Готовый учебный артефакт, расчёты, матрица соответствия требованиям и список непроверенных/неизвестных данных.

## Контроль качества
Методичка имеет приоритет над общими предпочтениями. Не добавлять лишние HTML-теги, атрибуты, расчёты или разделы. Не выдавать выдуманный эксперимент за реальный.

## Ограничения и безопасность
Не приписывать студенту невыполненные измерения и не создавать фиктивные источники. Не скрывать допущения и пробелы в исходных данных.

## Примеры
- Проверить лабораторную по конкретному варианту и страницам методички.
- Отредактировать только выделенные красным поля дневника практики.
- Рассчитать каждое положение механизма отдельно и сверить итоговую таблицу.

## Источники
Внутренняя методика из повторяющихся учебных задач и правил контроля качества AI Skills Library.
