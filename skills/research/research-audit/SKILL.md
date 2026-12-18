---
id: research-audit
name: Аудит внешних решений и источников
kind: skill
category: research
subcategory: technology
summary: Проверяет Skills, GitHub-проекты, MCP, библиотеки, фреймворки и публикации по первоисточникам и единым критериям.
source_type: internal
source_url: null
upstream_repository: null
status: draft
tier: unassessed
rating: null
rating_rationale: Внутренняя методика по исходному брифу; нуждается в полевых проверках.
priority: high
license: internal
pricing: free
last_checked: "2026-12-18"
last_activity: null
github:
  stars: null
  forks: null
compatibility:
  agent_skills: unknown
  chatgpt_native: partial
  chatgpt_connector: partial
  mcp_client: partial
  external_runtime: optional
  local_gui_cli: optional
security:
  review_status: reviewed
  risk_level: medium
tags: [github, due-diligence, sources, compatibility, license, security]
evidence:
  - title: Исходный проектный бриф пользователя
    url: null
    checked_on: "2026-12-18"
    notes: Определены требования к источникам, GitHub-метрикам, лицензиям, совместимости и безопасности.
---

# Аудит внешних решений и источников

## Цель
Рекомендовать не самые громкие проекты, а наиболее подходящие и проверяемые решения для конкретной задачи и среды.

## Карта источников
1. Upstream GitHub repository и исходники.
2. Официальная документация, changelog, releases.
3. Реестр пакетов, LICENSE и политика безопасности.
4. Issue, PR, discussions и пользовательские кейсы.
5. Научные публикации, benchmark и независимые обзоры.
6. Сообщества и отзывы как дополнительные, а не единственные доказательства.

## Протокол проверки GitHub
- подтвердить официальный owner/repository;
- записать stars и forks с датой проверки;
- зафиксировать последнюю активность и релиз;
- исследовать open/closed issues, PR и discussions;
- найти лицензию и проверить ограничения;
- проверить setup, зависимости, permissions и примеры;
- оценить maintenance risk, совместимость и стоимость эксплуатации;
- сопоставить с альтернативами.

## Проверка Skills
Отличить готовый Skill от prompt, tutorial, framework, MCP tool и agent profile. Установить фактический формат, структуру файлов, способ установки, runtime и поддерживаемые клиенты.

## Научные публикации
Записывать название, авторов, площадку, дату, DOI/arXiv, методику, выборку, вывод и ограничения. Отделять peer-reviewed работу, preprint, blog post и маркетинговый материал.

## Итоговая карточка
Назначение, первоисточник, дата проверки, метрики, license, pricing, совместимость по уровням, безопасность, score, tier, ограничения, альтернативы и причина рекомендации.

## Запреты
Не выдумывать метрики, лицензии, бесплатность или результаты. Не переносить claims в статус verified без evidence.
