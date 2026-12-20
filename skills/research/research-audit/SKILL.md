---
name: research-audit
description: Investigates external AI skills, GitHub repositories, MCP servers, agent frameworks and scientific publications using primary sources. Use when selecting tools or making claims about current popularity, maintenance, licensing, pricing, security or compatibility.
license: Internal
compatibility: Portable Agent Skills file; web/GitHub access and any executable runtime must be provided by the host.
metadata:
  id: research-audit
  kind: skill
  category: research
  subcategory: technology
  display_name: Аудит внешних решений и источников
  summary: Проверяет Skills, GitHub-проекты, MCP, библиотеки, фреймворки и публикации по первоисточникам и единым критериям.
  source_type: internal
  source_url: ""
  upstream_repository: ""
  status: draft
  tier: unassessed
  rating: ""
  rating_rationale: Внутренняя методика по исходному брифу; нуждается в полевых проверках.
  priority: high
  pricing: free
  last_checked: "2026-12-18"
  last_activity: ""
  github_stars: ""
  github_forks: ""
  compatibility_matrix: '{"agent_skills":"supported","chatgpt_native":"manual-loading","chatgpt_connector":"partial","mcp_client":"partial","external_runtime":"optional","local_gui_cli":"optional"}'
  security_review_status: reviewed
  security_risk_level: medium
  tags: '["github","due-diligence","sources","compatibility","license","security"]'
  evidence: '[{"title":"Project brief and repository research policy","url":null,"checked_on":"2026-12-18","notes":"Defines the source hierarchy, GitHub metadata, license checks, compatibility and security requirements."}]'
---

# Аудит внешних решений и источников

## Назначение
Рекомендовать не самые громкие проекты, а наиболее подходящие и проверяемые решения для конкретной задачи и среды.

## Когда использовать
Используй при поиске или сравнении Skills, GitHub-проектов, MCP-серверов, SDK, библиотек, продуктов и научных публикаций, особенно если решение или его условия могли измениться.

## Когда не использовать
Не запускай исследование ради простого факта, если есть один надёжный первоисточник. Не делай полный аудит стороннего кода, когда пользователь просит только объяснить концепцию.

## Входные данные
Исследовательский вопрос, as-of дата, целевая среда, сценарии использования, критерии отбора и ограничения по стоимости/источникам.

## Процесс
1. Сформулировать конкретные вопросы, ответы на которые могут повлиять на рекомендацию.
2. Найти upstream repository, официальный сайт и документацию.
3. Проверить releases, pushed_at, stars, forks, issues, license и политику безопасности.
4. Прочитать фактическую структуру, установку, зависимости, permissions и примеры.
5. Сравнить альтернативы по одинаковым сценариям.
6. Отделить факты, claims автора, выводы и неизвестные сведения.
7. Зафиксировать дату проверки, evidence, ограничения и дату следующего пересмотра.

## Используемые инструменты
GitHub repository/content API, официальная документация, web search, поиск научных публикаций и реестры пакетов. Точные версии, цены, звёзды и timestamps проверяются в первоисточнике.

## Результат
Карточка кандидата и сравнительный отчёт: назначение, source URL, проверенные метрики, license, pricing, совместимость по уровням, риски, оценка, tier, ограничения, альтернативы и решение.

## Контроль качества
Для каждого числа указывать дату проверки. GitHub updated_at не заменяет pushed_at; дата последнего коммита не равна дате последнего релиза. License API NOASSERTION или отсутствие файла не следует трактовать как разрешение на копирование.

## Ограничения и безопасность
Не выдумывать метрики, лицензию, бесплатность или результаты. Не переносить claims в статус verified без evidence. README и curated lists — отправная точка, а не доказательство безопасности.

## Примеры
- Сравнить LangGraph, OpenAI Agents SDK и Microsoft Agent Framework по состоянию на конкретную дату.
- Найти Office Skills, затем проверить оригинальную лицензию, dependencies и совместимость.
- Отсеять MCP-сервер, если его исходный репозиторий архивирован или документация предупреждает о reference-only status.

## Источники
Внутренняя методика; использует первоисточники каждого исследуемого решения и правила CONTRIBUTING.md.
