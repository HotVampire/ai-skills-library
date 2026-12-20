# Автоматическая сборка каталога

## 1. Источники

- skills/**/SKILL.md — переносимые Agent Skills;
- agents/**/AGENT.md — профили-шаблоны ролей;
- integrations/**/INTEGRATION.md — приложения, MCP, API и коннекторы.

Каждый первичный файл является источником истины для своей записи. CATALOG.md и catalog/index.json генерируются; вручную их не редактировать.

## 2. Strict YAML / JSON

scripts/repo_validation.py предоставляет:
- YAML SafeLoader на базе YAML 1.2 для булевых значений: GitHub ключ on сохраняется строкой, true/false — bool;
- запрет дублирующихся YAML mapping keys;
- JSON loader с запретом повторяющихся object keys.

Эти проверки защищают, в частности, GitHub Actions workflow и машинно-читаемые реестры от тихой потери значений при парсинге.

## 3. Agent Skills и внутренняя модель

Для Skill обязательны стандартные name и description. Дополнительные поля: license, compatibility, metadata и allowed-tools по спецификации. Внутренняя metadata должна быть string-to-string.

Каталог валидирует:
- name, slug, длину, совпадение с папкой;
- required metadata и unique ids;
- категории, статусы и tier;
- ISO dates для last_checked/evidence;
- evidence schema;
- tags;
- полную 6-dimensional compatibility matrix;
- допустимые security review/risk values;
- 11 внутренних разделов;
- references между agents, skills и integrations.

Для профилей ролей проверяются YAML, идентификаторы, поля-массивы и cross references. Для integration cards проверяются compatibility dimensions и security metadata. Данные compatibility не должны выводить общую MCP-совместимость из факта подключения ChatGPT app.

## 4. Генерируемые файлы

- CATALOG.md — человекочитаемый список;
- catalog/index.json — JSON records для скриптов и интеграций.

Сборка детерминирована: не подставляет текущие даты, рейтинги или неизвестные сведения.

## 5. Поиск Skills

scripts/search_catalog.py предоставляет локальный zero-dependency поиск по ID, имени, description, summary, category и tags.

Примеры из корня:
    py scripts/search_catalog.py GitHub --kind skill
    py scripts/search_catalog.py "financial model" --category personal-finance
    py scripts/search_catalog.py --kind skill --status draft --json
    py scripts/search_catalog.py --list-categories

Фильтры: --kind, --category, --status, --tag, --limit. JSON result пригоден для последующей автоматизации; скрипт не исполняет инструкции найденного Skill.

## 6. Локальная проверка

    py scripts/build_catalog.py
    py scripts/build_catalog.py --check
    py scripts/search_catalog.py GitHub --kind skill
    py -m unittest discover -s tests -v
    py scripts/audit_repo.py --full
    py scripts/audit_repo.py --full --json

## 7. Структурированный аудит

scripts/audit_repo.py --full выдаёт результаты по каждому check:
- PASS — проверка выполнена и прошла;
- FAIL — найдено нарушение; полный audit возвращает ненулевой код;
- WARNING — ограниченная проверка или известная неопределённость;
- SKIPPED — проверка не выполнялась / инструмент или доступ недоступен.

Отдельные проверки охватывают:
- catalogue structure and generated outputs;
- relative Markdown links, including path escape attempts;
- configured known secret patterns in readable current files;
- strict JSON/YAML parsing and duplicate keys;
- Skill front matter;
- Python syntax;
- GitHub Actions trigger/permissions/pinning/no-write policy;
- exact AGENT.md to Skills Matrix mapping;
- one evaluation scenario per Skill;
- repository policy files;
- unit tests;
- Git diff check, fsck and worktree status.

В режиме --json каждый check имеет имя, статус и описание; в payload присутствует summary counts. Общий exit code равен 1 только при FAIL. WARNING/SKIPPED явно сохраняются и не маскируются под PASS.

## 8. Безопасность и ограничения

- Configured secret-pattern scan — ограниченный поиск нескольких известных token formats в текстах текущей рабочей копии. Не проверяет все возможные секреты и всю Git history.
- Gitleaks, Trivy, Semgrep, actionlint, zizmor и внешний skills-ref validator запускаются только если доступны и согласованы. В этой Phase инструменты отсутствуют и отмечаются SKIPPED.
- Локальный workflow policy check не равен GitHub cloud execution и не проверяет все repository settings.
- Dirty Git tree отмечается WARNING, но audit его не изменяет.
- Отсутствие findings не является доказательством абсолютной безопасности.

## 9. CI

Оба локальных workflow имеют contents: read, external Actions закреплены по full commit SHA. CI только проверяет; генерация выполняется локально, commit/push и publication не автоматизированы. Удалённый GitHub может ещё содержать прежний workflow до отдельного разрешённого publish.


## Copyright / provenance metadata

The optional Agent Skills `license` front-matter field must not be populated with `Internal`. If the applicable rights-holder and permission are not confirmed, leave the field absent; the generated catalog will display `unknown`. Do not infer permissions from source links, file extensions, public availability, or the presence of a licence in another project.

The current personal-library register is generated/checked with:

    py scripts/library_registry.py --build --check
    py scripts/library_registry.py --check --json

The current registry separates repository files, catalogue items, external references and scoped rights evidence. Its defaults are unknown/null; URL presence, Git metadata and the legacy source_type field do not determine origin or permissions. The Phase 3.2 registry and scripts/provenance_audit.py are retained as a historical snapshot/tool and must not be rebuilt for current governance. The current registry is not legal advice and does not establish copyright ownership or licence compatibility.
