# AI Skills Library

Персональная библиотека переносимых Agent Skills, профилей ролей, интеграций и инженерных правил для работы с задачами и программными проектами.

> **State as of 2026-12-24:** Phase 2, Phase 3, and Phase 3.1 were published in `b9e315c`; Phase 3.2 was published in `c57e8e4`. Phase 3.3 establishes personal-library provenance and source-rights governance. The catalogue contains 28 Skills (25 general and 3 personal workflow Skills), 12 role profiles, and 3 integration cards. All Skills remain `draft` because behavioral evaluation in a target Agent Runtime has not been run.

## Принципы

1. **Один источник правды.** Каждая сущность хранится в собственной карточке; CATALOG.md и catalog/index.json генерируются автоматически.
2. **Открытый формат.** Skills используют Agent Skills front matter (name, description и optional standard fields). Внутренние атрибуты размещаются в string-only metadata.
3. **Сущности разделены.** Skill — переносимая инструкция; Agent — шаблон роли; Integration — подключаемый инструмент; Framework — сменный runtime для исполнения.
4. **Никаких выдуманных метрик.** Неизвестные звёзды, лицензии, цены и даты отмечаются как unknown.
5. **Совместимость отдельно от качества.** Правильный формат SKILL.md не означает, что клиент автоматически загрузит его.
6. **Минимальная оркестрация.** На простую задачу назначается один исполнитель; дополнительные исполнители создаются только для независимых или специализированных частей.
7. **Безопасность по умолчанию.** Чужие Skills и MCP не запускаются автоматически, права минимальны, опасные действия требуют подтверждения.
8. **Runtime portability.** Skills и профили не привязаны к PydanticAI, LangGraph, CrewAI, OpenAI Agents SDK или другим framework.

## Быстрый старт

Требуется Python 3.10+ и локальное виртуальное окружение с зависимостями из requirements.txt.

    py -m venv .venv
    .\.venv\Scripts\Activate.ps1
    py -m pip install -r requirements.txt
    py scripts/build_catalog.py

Проверка и тесты:

    py scripts/build_catalog.py --check
    py -m unittest discover -s tests -v
    py scripts/audit_repo.py --full
    py scripts/audit_repo.py --full --json
    py scripts/library_registry.py --check --json

## Поиск по каталогу

Поиск работает офлайн по уже сгенерированному catalog/index.json; новые пакеты для него не нужны.

    py scripts/search_catalog.py GitHub --kind skill
    py scripts/search_catalog.py "financial model" --category personal-finance
    py scripts/search_catalog.py --kind skill --status draft --json
    py scripts/search_catalog.py --list-categories

Доступны фильтры --kind, --category, --status, --tag, --limit. Результат можно получить как обычный список или JSON для автоматизации.

## Добавление Skill

Создай папку skills/<category>/<subcategory>/<skill-id>/, скопируй templates/SKILL.md и заполни YAML front matter. Поле name должно совпадать с именем каталога; отображаемое имя хранится в metadata.display_name. Следуй docs/skill-quality-standard.md и CONTRIBUTING.md.

Структурный сценарий проверки не означает, что Skill испытан в реальной среде. Для повышения статуса требуется evidence согласно lifecycle.

## Навигация

| Раздел | Назначение |
|---|---|
| CATALOG.md | Главный автоматически обновляемый список Skills, агентов и интеграций |
| catalog/index.json | Машиночитаемый реестр |
| skills/ | Skills: инструкции и ресурсы в открытом формате |
| agents/ | Профили-шаблоны ролей и матрица навыков |
| orchestration/ | Маршрутизация, протоколы делегирования и контроль качества |
| integrations/ | MCP, приложения и API |
| rules/ | Общие правила работы с кодовыми репозиториями |
| research/ | Источники, реестры и технические сравнения |
| evaluations/ | Воспроизводимые сценарии оценки Skills |
| docs/ | Архитектура, методика, безопасность и стандарты |
| templates/ | Шаблоны новых записей |
| scripts/ | Генерация, поиск и аудит |
| tests/ | Автоматические проверки |

## Статусы и оценка

- S/A/B/C/D — уровень рекомендации после оценки.
- unassessed — доказательств недостаточно.
- Жизненный цикл внутренних Skills: draft → reviewed → tested → verified.
- candidate / reviewing — промежуточные состояния; также возможны rejected и deprecated.
- not_run означает, что сценарий записан, но не исполнялся.
- Запись не считается tested или verified только потому, что корректно оформлена или добавлена в evaluation dataset.

## Аудит

scripts/audit_repo.py --full выдаёт четыре независимых статуса:
- PASS — проверка выполнена и пройдена;
- FAIL — найдено нарушение;
- WARNING — ограниченная проверка/неопределённость;
- SKIPPED — проверка не выполнялась или инструмент недоступен.

Для машинной обработки используй --json. WARNING и SKIPPED никогда не выдаются за PASS. Configured secret-pattern scan ограничен и не заменяет специализированный scanner или проверку Git history.

## Автоматизация и CI

GitHub Actions выполняет read-only проверку с contents: read и full-SHA pins. Workflow не создаёт commits и не делает push. Генерация каталога и поиск работают локально. Публикация остаётся отдельным решением владельца.

## Текущее содержимое

- 28 Skills: 25 general Skills across core, research, development, design, Office, QA/security, DevOps, education, business/finance and writing; plus 3 personal workflow Skills for mail triage, Apple Reminders and daily planning.
- 12 профилей: координатор, руководители направлений, исполнители и проверяющие. Это шаблоны, а не постоянно работающие агенты.
- 3 интеграции: Desktop Commander, GitHub connector, TinyFish browser automation. Cards describe only confirmed scope.
- 28 evaluation smoke scenarios authored; all execution_status not_run.
- Research: внешние каталоги Skills/MCP/frameworks, Git/GitHub, supply chain, научные работы и maintenance recommendations.

## Ограничения

- Наличие профиля не означает запуск отдельного автономного процесса.
- Наличие записи о MCP или приложении не означает, что standalone runtime может вызвать его инструменты.
- ChatGPT connectors и локальные CLI — разные среды с разными permissions.
- Непроведённые проверки имеют статус SKIPPED/not_run.
- Внешние кандидаты не устанавливаются и не копируются без отдельной проверки.
- Commit, push, merge, release и deployment требуют соответствующего разрешения.
- Удалённый GitHub workflow может отличаться от локальной версии до отдельного разрешённого publish.

## Цель

Построить расширяемую рабочую среду, которая подбирает минимально достаточные компетенции и инструменты, безопасно выполняет задачу и независимо проверяет результат.

## Личная библиотека и права

AI Skills Library — личная коллекция и справочник, а не заявление о том, что владелец является автором всех включённых материалов. Каталогизация, Git commit и наличие файла не подтверждают авторство или правообладание. Для каждого материала отдельно фиксируются источник, автор, правообладатель (если установлены), лицензия и разрешения на хранение, изменение и распространение. Неизвестные значения остаются `unknown`/`null`.

Общая лицензия на содержимое репозитория не назначена. Корневые `LICENSE` и `NOTICE` отсутствуют намеренно: библиотека содержит разнородные материалы с разными авторами и условиями. Наличие ссылки, публичность GitHub или legacy-поле `source_type` не являются разрешением на повторное использование.

Текущая модель и правила: `research/phase-3.3-library-governance.md`, `research/phase-3.3-source-and-rights-policy.md`, `research/phase-3.3-licensing-decision.md`, `research/phase-3.3-skills-usage.md`. Актуальный машинный реестр: `research/library-materials-registry.json`. Документы и реестр Phase 3.2 сохранены как исторический этап.

Для генерации и проверки актуального реестра используй `py scripts/library_registry.py --build --check`.
