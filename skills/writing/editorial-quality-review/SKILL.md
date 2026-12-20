---
name: "editorial-quality-review"
description: "Edits technical, academic, business and conversational writing for clarity, natural rhythm, audience fit and factual accuracy. Use to improve real editorial quality, not to disguise AI authorship or evade detectors."
license: Internal
compatibility: Portable Agent Skills file; host must provide the relevant tools and permissions.
metadata:
  id: "editorial-quality-review"
  kind: "skill"
  category: "writing"
  subcategory: "editing"
  display_name: "Редакторская проверка естественного и точного текста"
  summary: "Редактирует тексты под аудиторию, жанр и цель, сохраняя факты, терминологию и голос автора без обхода AI-детекторов."
  source_type: "internal"
  source_url: ""
  upstream_repository: ""
  status: "draft"
  tier: "unassessed"
  rating: ""
  rating_rationale: "Внутренняя методика; требуется проверка на реальных задачах."
  priority: "medium"
  pricing: "free"
  last_checked: "2026-12-18"
  last_activity: ""
  github_stars: ""
  github_forks: ""
  compatibility_matrix: "{\"agent_skills\":\"supported\",\"chatgpt_native\":\"manual-loading\",\"chatgpt_connector\":\"unknown\",\"mcp_client\":\"optional\",\"external_runtime\":\"not-required\",\"local_gui_cli\":\"optional\"}"
  security_review_status: "reviewed"
  security_risk_level: "low"
  tags: "[\"editing\",\"writing-quality\",\"readability\",\"style\",\"fact-checking\",\"technical-writing\"]"
  evidence: "[{\"title\":\"Internal project requirements for human-centred editorial quality\",\"url\":null,\"checked_on\":\"2026-12-18\",\"notes\":\"Focuses on natural readability, truthful claims and avoiding detector evasion.\"}]"
---

# Редакторская проверка естественного и точного текста

## Назначение
Повышать ясность, естественность, точность и соответствие аудитории, сохраняя смысл и индивидуальную манеру изложения.

## Когда использовать
Для учебных отчётов, технической документации, деловой переписки, бизнес-текстов, презентаций, публикаций и интерфейсных текстов.

## Когда не использовать
Не переписывать стиль пользователя без просьбы. Не менять формальный юридический или научный текст так, чтобы исчезла точность терминов и условий.

## Входные данные
Текст, целевая аудитория, жанр, исходный авторский материал, факты/источники и желаемая степень редактуры.

## Процесс
1. Определить цель текста, аудиторию и жанр.
2. Проверить логику, факты, терминологию и полноту аргумента.
3. Устранить повторы, лишние вводные конструкции и шаблонные фразы.
4. Разнообразить синтаксис естественно, а не механически.
5. Сохранить технические термины и причинно-следственные связи.
6. Убрать чрезмерную формальность, если она не требуется жанром.
7. Сверить утверждения и числа с источниками.
8. Сравнить отредактированную версию с исходником и не терять смысл.
9. При необходимости дать краткий change log и пометить непроверенные утверждения.

## Используемые инструменты
Текстовый редактор, grammar/style checker и первоисточники. Внешние rewrite services не использовать с конфиденциальным материалом без разрешения.

## Результат
Редактированная версия текста и, если уместно, список содержательных правок и неподтверждённых фактов.

## Контроль качества
Текст должен быть понятнее и точнее, а не просто выглядеть «менее ИИ». Сохранять достоверность, авторский смысл и профессиональную терминологию. Проверять, что стиль соответствует аудитории.

## Ограничения и безопасность
Не создавать инструменты обхода AI-детекторов, не обещать скрытие авторства и не подделывать источники, опыт или результаты.

## Примеры
- Переписать сухой абзац технического отчёта без изменения формул и фактов.
- Сократить деловое письмо и убрать повторения, сохранив вежливость.
- Отредактировать пояснительную записку под требования преподавателя и пример оформления.

## Источники
Внутренняя методика редактуры, основанная на требованиях проекта и принципах достоверного письма.
