---
name: daily-reminders-planning
description: Turn a bounded list of user-approved tasks into a realistic daily plan using Apple Reminders dates, times, and priorities. Use for day planning and workload distribution; do not create calendar events or change reminders without confirmation.
compatibility: Requires a user-provided task list or separately verified Reminders tool. Scheduled Reminders display in Calendar depends on Apple OS/account configuration.
metadata:
  id: daily-reminders-planning
  kind: skill
  category: personal
  subcategory: daily-planning
  display_name: Планирование дня по Apple Reminders
  summary: Распределяет подтверждённые задачи по дню без перегрузки, сохраняя Reminders источником задач и Calendar представлением расписания.
  source_type: unknown
  source_url: ""
  upstream_repository: ""
  status: draft
  tier: unassessed
  rating: ""
  rating_rationale: ""
  priority: high
  pricing: unknown
  last_checked: "2026-12-24"
  last_activity: ""
  github_stars: ""
  github_forks: ""
  compatibility_matrix: '{"agent_skills":"supported","chatgpt_native":"manual-loading","chatgpt_connector":"unknown","mcp_client":"unknown","external_runtime":"unknown","local_gui_cli":"recommended"}'
  security_review_status: not_reviewed
  security_risk_level: medium
  tags: '["personal","daily-planning","reminders","calendar","icloud"]'
  evidence: '[{"title":"Use reminders in Calendar on Mac","url":"https://support.apple.com/en-by/guide/calendar/icl873b9a527/16.0/mac/26","checked_on":"2026-12-24","notes":"Apple documents showing scheduled Reminders in Calendar; all-day reminders appear in the all-day area and timed reminders at their scheduled time."},{"title":"Create custom Smart Lists in Reminders on Mac","url":"https://support.apple.com/en-mide/guide/reminders/remnfec66479/mac","checked_on":"2026-12-24","notes":"Apple documents Smart List filters including tags, date, time, priority, flag and list, with updated iCloud Reminders caveats."}]'
---

# Планирование дня по Apple Reminders

## Назначение
Составить выполнимый план дня на основе списка задач, доступного времени, сроков и приоритетов. Reminders остаётся списком задач; Calendar показывает задачи с датой/временем.

## Когда использовать
Пользователь просит разложить подтверждённые задачи по сегодня/неделе или подготовить план для Reminders.

## Когда не использовать
Не планируй без даты/часового пояса, если от этого зависит точное время; не делай вид, что знаешь занятость пользователя, когда календарь недоступен. Не создавай блоки событий Calendar, если пользователь просил именно задачи.

## Входные данные
Список задач, явные сроки, приоритеты, доступные временные окна, фиксированные встречи и предпочтения по длительности/перерывам. Если оценки длительности нет — используй диапазон или пометь оценку как предположение.

## Процесс
1. Работай с ограниченным списком задач и календарных конфликтов; не загружай почтовые треды повторно.
2. Зафиксируй жёсткие сроки и обязательства. Раздели «сделать в этот день» и «напомнить в это время».
3. Оцени объём, сгруппируй похожие задачи и оставь резерв на переходы и непредвиденное. Не заполняй весь день задачами.
4. Предложи короткий порядок: обязательное, важное, гибкое, переносимое. Если задач больше, чем вместимость, покажи, что перенести и почему.
5. Покажи план изменений в Reminders и запроси подтверждение перед записью. Не превращай каждую задачу в отдельное событие.
6. При записи используй срок/время только при подтверждённой интерпретации. Задачи с датой могут отображаться в Calendar через Scheduled Reminders; не создавай вторую копию как Calendar event.
7. Сообщи, что для отображения на iPhone нужен один Apple Account и включённый iCloud Reminders на соответствующих устройствах. Не меняй системные настройки автоматически.

## Используемые инструменты
Текущий список задач и календарная доступность, если пользователь предоставил их или инструмент явно доступен. Для фактической записи нужен проверенный Reminders tool; иначе верни план для ручного ввода.

## Результат
Краткий дневной план с временными окнами, предположениями длительности, переносами и отдельным перечнем изменений, которые ожидают подтверждения.

## Контроль качества
- Жёсткие сроки сохранены, а предположения подписаны.
- Нет конфликтов с известными встречами и нет нереалистичной загрузки.
- Не создано дублирующих Calendar events для задач Reminders.
- План ограничен только теми записями, на которые пользователь согласился.

## Ограничения и безопасность
Необходимые данные о здоровье, финансах и частных делах не дублируй в названия напоминаний без нужды. Не меняй системные настройки iCloud, списки массово и существующие даты без согласования. Доступ к устройству или Apple Account не предполагается.

## Примеры
Из 6 задач с 4 часами доступного времени план ставит 2 срочные и 1 важную, группирует короткие поручения, а остальные предлагает перенести; запись ожидает подтверждения.

## Источники
- Apple, [Use reminders in Calendar on Mac](https://support.apple.com/en-by/guide/calendar/icl873b9a527/16.0/mac/26), проверено 2026-12-24.
- Apple, [Create custom Smart Lists in Reminders on Mac](https://support.apple.com/en-mide/guide/reminders/remnfec66479/mac), проверено 2026-12-24.
