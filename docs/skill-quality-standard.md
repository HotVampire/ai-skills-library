# Стандарт качества Agent Skills

**Версия стандарта библиотеки:** 1.1\
**Последняя ревизия:** 20.12.2026\
**Нормативный источник формата:** https://agentskills.io/specification

## 1. Два уровня требований

Библиотека различает:

1. **Совместимость формата Agent Skills** — поля, ограничения имени и структура, установленные открытой спецификацией.
2. **Внутренний стандарт качества** — дополнительные правила AI Skills Library: полнота, безопасность, доказательства, категоризация, практическая применимость и оценка.

Не представляй внутренние требования к содержанию как требования внешней спецификации.

## 2. Формат SKILL.md

Каждый Skill хранится в собственной папке с файлом SKILL.md. Стандартные обязательные поля front matter:

- name — 1–64 символа; lowercase letters, digits and single hyphens; без начального/конечного дефиса и двойного дефиса; совпадает с именем родительской папки.
- description — непустая строка до 1024 символов; объясняет, что делает Skill и когда его активировать.

Дополнительные стандартные поля:
- license;
- compatibility — строка до 500 символов;
- metadata — mapping из строковых ключей в строковые значения;
- allowed-tools — экспериментальное поле; поддержка зависит от клиента.

Внутренние поля AI Skills Library располагаются в metadata. Каталог нормализует их в машиночитаемый JSON.

## 3. Внутренние обязательные разделы

Для предсказуемого применения библиотека требует:
1. Назначение.
2. Когда использовать.
3. Когда не использовать.
4. Входные данные.
5. Процесс.
6. Используемые инструменты.
7. Результат.
8. Контроль качества.
9. Ограничения и безопасность.
10. Примеры.
11. Источники.

Это требование библиотеки, а не ограничение внешней спецификации.

## 4. Progressive disclosure и ресурсы

- Метаданные должны помогать решить, следует ли загружать Skill.
- Основной SKILL.md содержит рабочую инструкцию и остаётся компактным; справочники выносятся в references/, исполняемые скрипты — в scripts/, статические файлы — в assets/.
- Ссылки из Skill должны быть относительными и не создавать длинных цепочек переходов.
- Не помещай всю библиотечную документацию внутрь каждого Skill.
- Не привязывай переносимую процедуру к конкретному Agent Runtime без необходимости.

## 5. Внутренние метаданные

Минимально необходимы:
- id, kind=skill, category, summary, status;
- display_name, priority, tier;
- source_type (legacy discovery hint only; never authorship evidence), source_url, upstream_repository, pricing, last_checked, last_activity;
- origin_type and material_category are tracked in the central library registry; unknown is the default until evidence is checked;
- github_stars, github_forks или пустая строка, если неизвестны;
- compatibility_matrix — JSON object в виде строки;
- security_review_status, security_risk_level;
- tags, evidence — JSON arrays в виде строк.

Неизвестные значения остаются пустыми/unknown. Сборщик не должен автоматически подставлять текущие звёзды, даты или лицензии.

### Compatibility matrix

Фиксируй шесть измерений отдельно:
- agent_skills;
- chatgpt_native;
- chatgpt_connector;
- mcp_client;
- external_runtime;
- local_gui_cli.

Значения должны соответствовать docs/compatibility.md. unknown предпочтительнее предположения. Наличие connector не означает, что его можно использовать произвольным MCP-клиентом.

### Evidence record

Каждый элемент evidence — объект с:
- title — название источника или сценария;
- checked_on — дата ISO YYYY-MM-DD;
- notes — что именно подтверждено;
- url — необязательная строка URL.

Один источник не должен служить доказательством функций, которые в нём не описаны.

## 6. Статусы качества и жизненный цикл

Статус отражает качество конкретной карточки и практическую проверку, а не популярность и не количество разделов.

| Status | Значение | Минимальное основание |
|---|---|---|
| draft | Черновик или внутренний Skill без независимой проверки | Карточка создана, но практическая оценка не завершена |
| candidate | Найден внешний кандидат | Зафиксирован источник и предстоит аудит/отбор |
| reviewing | Идёт проверка | Есть план проверки и явно обозначенные открытые вопросы |
| reviewed | Проведён независимый статический/содержательный review | Дата и evidence с scope проверки; блокирующие противоречия устранены |
| tested | Выполнен сценарий в целевой среде | Есть исполненный сценарий, версия среды/инструментов, фактический результат и критерии PASS |
| verified | Выполнен весь применимый набор проверок | Формат, review, тесты, безопасность, compatibility evidence и отсутствие нерешённых блокирующих проблем |
| active_current_session | Интеграция использовалась сейчас | Scope текущей сессии чётко указан; не является общим статусом качества Skill |
| rejected | Не прошёл отбор | Причина отказа и доказательство |
| deprecated | Больше не рекомендуется | Причина и безопасная альтернатива, если она есть |

Нормальная последовательность для внутреннего Skill: draft → reviewed → tested → verified. Переходы можно пропустить только при документированной причине и достаточных evidence. candidate и reviewing — рабочие состояния.

Ни один статус не означает сертификацию, универсальную совместимость или абсолютную безопасность.

## 7. Критерии перехода

### draft → reviewed
- корректный front matter и ID;
- отсутствие дублей и конфликтов;
- назначение и activation criteria однозначны;
- входы, выходы, ограничения и permissions определены;
- независимая проверка логики, источников и безопасности;
- дата и evidence статического review.

### reviewed → tested
- есть воспроизводимый тестовый сценарий;
- он был реально выполнен в указанной среде;
- сохранены prompt/input, expected output, фактический результат, версия инструментов, дата и PASS/FAIL;
- критические safety invariants проверены.

### tested → verified
- пройдены все обязательные и применимые сценарии;
- проверена совместимость в заявленном scope;
- проведён независимый review;
- нет блокирующих рисков;
- все отклонения/ограничения отражены в карточке;
- доказательства актуальны и достаточны.

**Важно:** наличие сценария в evaluations/skill-scenarios.json не означает, что он был запущен. Статус not_run никогда не считается tested.

## 8. Практическая оценка и evidence

Для каждого Skill необходимо зафиксировать:
- какую задачу проверяли;
- входные данные или prompt;
- целевую среду/версию;
- критерии PASS/FAIL;
- фактический результат;
- safety checks;
- независимого проверяющего или метод проверки;
- дату и ограничения.

При неполном тесте сохраняй draft/reviewed, а не завышай статус.

## 9. Автоматические проверки

build_catalog.py проверяет:
- Agent Skills front matter, name, description и compatibility;
- string-only metadata;
- уникальные ID и совпадение ID с папкой;
- status, tier, rating, priority, tags и evidence structure;
- compatibility dimensions и допустимые значения;
- ISO dates;
- обязательные разделы;
- agent/integration references;
- актуальность CATALOG.md и catalog/index.json.

audit_repo.py --full дополнительно проверяет JSON/YAML и duplicate keys, Python syntax, relative Markdown links, точное соответствие Skills Matrix профилям, наличие evaluation scenario на каждый Skill, GitHub Actions policy, repository rules, tests, diff check и Git fsck. Provenance-registry coverage and unverified rights are reported as WARNING, not legal clearance.

Автоматические проверки формата не доказывают поведенческую полезность Skills.

## 10. Условия отклонения

Skill не проходит внутренний review, если:
- дублирует существующую компетенцию без понятной границы;
- описание не позволяет определить момент активации;
- требует чрезмерных или неизвестных прав;
- содержит непроверенные claims и выдуманные evidence;
- копирует сторонний материал без правомерной основы;
- скрывает ограничения или предлагает несанкционированные действия;
- подменяет тестирование наличием Markdown/YAML;
- выдаёт использование ChatGPT connector за generic MCP compatibility.

## 11. Источники

- Agent Skills specification: https://agentskills.io/specification
- Microsoft Agent Skills: https://github.com/microsoft/skills
- Vercel Skills CLI: https://github.com/vercel-labs/skills

**Ограничение:** локальные проверки реализованы в библиотеке. Внешний skills-ref validate в этой фазе не устанавливался и не запускался.



## 12. Copyright, provenance and licence fields

- The Agent Skills `license` field is optional. Set it only when the applicable rightsholder, licence scope and redistribution permission are confirmed.
- Never use `Internal` as a licence: it is not an SPDX identifier and does not grant any rights.
- When the licence is absent or unverified, omit the `license` field. The generated catalogue displays `unknown`; this does not mean public domain or open-source permission.
- For Skills informed by external documentation, record primary sources and the date checked. Distinguish original project wording and procedures from material actually adapted from a third party.
- Do not copy another Skill, source file, template, table, image, font or text until the exact upstream file, applicable LICENSE/NOTICE and derivative-work conditions have been checked.
- Upstream source authors and rightsholders are not the authors/rightsholders of this library's independent wording by default.
- Track current file, catalogue-item, external-reference and scoped rights records in research/library-materials-registry.json using scripts/library_registry.py.
- Keep research/content-provenance-registry.json as the frozen Phase 3.2 historical snapshot; its URL-based Original/Referenced labels are not current origin evidence.
- The current registry is traceability metadata, not legal clearance or ownership proof.
