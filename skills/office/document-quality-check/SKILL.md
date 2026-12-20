---
name: document-quality-check
description: Reviews and edits DOCX, XLSX and PPTX against the supplied methodology, examples and acceptance criteria. Use for university reports, practice diaries, spreadsheets, financial models and presentations where formatting and correctness both matter.
license: Internal
compatibility: Portable Agent Skills file; Office file operations require suitable document libraries or an installed Office application where visual verification is needed.
metadata:
  id: document-quality-check
  kind: skill
  category: office
  subcategory: quality
  display_name: Проверка документов по источнику и требованиям
  summary: Проверяет DOCX, XLSX и PPTX по исходной методичке, примерам и критериям пользователя без самовольного расширения требований.
  source_type: internal
  source_url: ""
  upstream_repository: ""
  status: draft
  tier: unassessed
  rating: ""
  rating_rationale: Внутренняя методика; требуется проверка на реальных документах.
  priority: high
  pricing: free
  last_checked: "2026-12-18"
  last_activity: ""
  github_stars: ""
  github_forks: ""
  compatibility_matrix: '{"agent_skills":"supported","chatgpt_native":"manual-loading","chatgpt_connector":"partial","mcp_client":"optional","external_runtime":"optional","local_gui_cli":"recommended"}'
  security_review_status: reviewed
  security_risk_level: low
  tags: '["word","excel","powerpoint","docx","xlsx","pptx","university","qa"]'
  evidence: '[{"title":"Project brief and recurring document requirements","url":null,"checked_on":"2026-12-18","notes":"Prioritizes methodology, source data, formula checking and visual acceptance."}]'
---

# Проверка документов по источнику и требованиям

## Назначение
Подготавливать документы и офисные файлы, которые отвечают исходным требованиям и открываются корректно, не добавляя лишнего оформления или несуществующих данных.

## Когда использовать
Используй для DOCX, XLSX, PPTX и связанных материалов: лабораторных, отчётов, дневников практики, курсовых, финансовых моделей, аналитических таблиц и бизнес-презентаций.

## Когда не использовать
Не применяй этот процесс к простому текстовому ответу без файла. Не создавай сложный дизайн, если требуется только проверить несколько формул или исправить один абзац.

## Входные данные
Исходный файл, методичка или шаблон, образец преподавателя/заказчика, комментарии пользователя, исходные данные и формат результата.

## Процесс
1. Зафиксировать источник требований и приоритет документов.
2. Составить матрицу «требование → место выполнения → доказательство → статус».
3. Определить объём изменений и сохранить все пользовательские правки.
4. DOCX: проверить структуру, стили, оглавление, поля, нумерацию, таблицы и разрывы страниц.
5. XLSX: проверить формулы, ссылки между листами, контрольные суммы, округления и единицы измерения.
6. PPTX: проверить историю презентации, сетку, типографику, читаемость и визуальную последовательность.
7. Открыть итоговый файл в целевом приложении или визуальном рендерере и проверить страницы/листы/слайды.
8. Сохранить результат и журнал изменений.

## Используемые инструменты
Python libraries (например, python-docx, openpyxl, python-pptx), доступный Office/LibreOffice, PDF renderers и Desktop Commander — только если они уже доступны в текущей среде и подходят задаче.

## Результат
Исправленный документ/книга/презентация, краткий перечень изменений и протокол проверки. Для таблиц — контрольные формулы и результаты; для отчёта — матрица соответствия.

## Контроль качества
- Не менять факты источника и не заполнять пробелы выдумкой.
- Проверять арифметику независимо, а не только формат ячеек.
- Оглавление должно быть динамическим и основанным на стилях заголовков, если этого требует задача.
- Не объявлять визуальную проверку пройденной, если файл не был открыт или отрендерен.

## Ограничения и безопасность
Не загружать документы с персональными или конфиденциальными данными в сторонние сервисы без разрешения. Не менять исходник без backup, если операция массовая или рискованная.

## Примеры
- Сверить дневник практики с методичкой и заполнить только те поля, для которых есть исходные данные.
- Пересчитать серию Excel-формул независимым способом.
- Проверить все слайды PPTX на обрезанный текст и несогласованные размеры.

## Источники
Внутренняя методика, основанная на повторяющихся требованиях к документам и контролю качества.
