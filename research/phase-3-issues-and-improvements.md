# Findings: проблемы и улучшения AI Skills Library

**Дата:** 20.12.2026\
**Состояние:** локальная рабочая копия, branch main, HEAD 33c37ca98b473509eec4023843501fdaa7d91190.\
**Важно:** найденные исправления остаются незакоммиченными; удалённый GitHub repo не изменялся.

## Приоритеты и findings

| ID | Severity | Finding / evidence | Последствие | Исправление | Проверка / остаток |
|---|---|---|---|---|---|
| F-01 | High | Старый .github/workflows/catalog-update.yml имел push trigger, contents: write, git commit и git push | CI мог самостоятельно менять main и публиковать файлы без отдельного подтверждения владельца | Workflow преобразован в workflow_dispatch only, contents: read, catalogue preview без commit/push | Workflow policy test проходит; remote пока содержит старую версию до разрешённого push |
| F-02 | Medium | Actions references в workflows использовали перемещаемые tags @v7 | Tag может быть переназначен; supply-chain pinning слабее | Оба Actions закреплены по полным SHA: checkout 3d3c42e... и setup-python 6d4fd22... | SHA подтверждены через GitHub commit API; actionlint/zizmor локально не запускались |
| F-03 | Medium | catalog-check.yml не запускался на изменениях rules/, docs/ и research/ | Обновления общих правил/документации могли не запускать PR checks | Расширены path filters на rules, orchestration, docs, research и корневые инструкции | YAML parse + tests проходят |
| F-04 | Medium | scripts/audit_repo.py проверял каталог, Markdown links и ограниченные patterns secrets, но не запускал tests и не проверял JSON/YAML/workflow policy | Аудит мог пропускать ошибки конфигурации и CI security regression | Добавлен --full: JSON/YAML parse, Python syntax, workflow permission/SHA/no-push checks, required rules и unittest suite | 9/9 tests и audit --full проходят |
| F-05 | Medium | Для работы с Git/repository engineering отсутствовал отдельный набор Skills и общих правил | Компетенции были частично размыты в общем workflow / Python / DevOps | Добавлены 5 Skills и 6 переносимых rules | Каталог 25 Skills; все имеют стандартный front matter и 11 разделов |
| F-06 | Medium | Обзорная матрица Skills/профилей не содержала новых Git компетенций | Координатор не мог выбирать точные Skills для Git/CI/security задач | Обновлены matrix и 4 существующих профиля: software-engineer, devops-engineer, qa-reviewer, security-reviewer | Cross-reference tests и matrix coverage проходят |
| F-07 | Medium | Полноценные repository quality/security tools отсутствовали в локальной среде | Нельзя подтвердить coverage специализированных сканеров | Введены detection и честные NOT_AVAILABLE статусы, подготовлены рекомендации без автоматической установки | gh, actionlint, zizmor, Gitleaks, Ruff, pytest, mypy, pre-commit, Trivy, Semgrep — не найдены; остаются not run |
| F-08 | Medium | Интеграционные карточки не дают standalone CLI автоматически использовать ChatGPT connectors | Смешение клиентских и локальных permissions могло дать ложное ощущение доступности инструментов | Уточнены правила и docs о раздельных trust boundaries | Подключение/вызов внешних GitHub/Browser/MCP инструментов в локальном runtime не реализовывалось |
| F-09 | Low | README и backlog фиксировали Phase 2 как текущий статус и устаревшие направления Git/Repository Engineering | Навигация и scope могли вводить в заблуждение | Обновлены README, research index, docs/research-backlog.md, docs/catalog-generation.md, skills README | Link and docs checks проходят |
| F-10 | Low | 20 старых Skills не имели отдельного документа, показывающего реальную применимость к самому проекту | Не было явного разделения применимых и неприменимых компетенций | Создана матрица применения всех 25 Skills | Статусы applied/partial/not applicable; нет автоматического повышения draft |
| F-11 | Informational | Secret scan покрывает только известные patterns в текущих текстовых файлах и не анализирует всю историю | Ложное чувство безопасности при формулировке «secrets отсутствуют» | Вывод переименован в configured secret-pattern scan; ограничения отражены в docs и Skill | Gitleaks/Trivy не доступны; Git history secrets scan не выполнен |
| F-12 | Informational | Все Skills остаются draft/unassessed | Нет доказательств для повышения до reviewed/tested/verified | Статусы сохранены, добавлена evidence matrix и конкретные тесты | Повышать статус можно только после отдельных практических evaluations |
| F-13 | Medium | Удалённый main: branch API сообщает protected=false, repository rulesets endpoint возвращает пустой список; detailed branch protection endpoint недоступен (403) | Не видно активной защиты main от force updates, deletion или обхода PR/check requirements | Зафиксировано как remote governance finding; никаких repository settings не менялось | Рекомендовано проверить protection в GitHub UI и включить подходящие правила вручную; подробная API проверка требует Admin permission |

## Что исправлено

1. Удалена автоматическая публикация каталога из CI.
2. Удалены write permissions; workflow validation read-only.
3. Actions закреплены по full commit SHA.
4. В PR path filters добавлены правила, документация, research и orchestration.
5. Реализован расширенный локальный audit command.
6. Добавлены 5 repository Skills и 6 общих policy documents.
7. Существующие профили расширены без создания новых постоянно работающих ролей.
8. Синхронизированы README, contributing, catalog docs, research backlog и matrix.

## Что осталось открытым

### Requires separate approval / tooling
- Установка и запуск Gitleaks или Trivy, actionlint/zizmor, Ruff; проверить версии, licenses, private repo policy и false positives.
- Изучить настройки GitHub private repository (branch rules, required checks, secret/dependency security features) только через подтверждённые read-only endpoints.
- Внешний Agent Skills validator.
- Запуск sandbox Git recovery/merge/conflict exercises в disposable repository.
- Полный security audit интеграций и third-party Actions source/runtime.
- Отдельная evaluation с LLM для Skills; unit tests структуры не заменяют поведенческую проверку.

### Remote repository
Локальные исправления F-01–F-04 ещё не опубликованы. GitHub remote не изменялся. Пока владелец не разрешит commit/push, удалённый workflow может продолжать содержать старую автоматическую публикацию. Рекомендуется не запускать remote workflow из старой версии до публикации read-only исправления.

## Git safety

- Commit: не выполнялся.
- Push: не выполнялся.
- Merge/release/tag: не выполнялись.
- Reset/clean/force operations: не выполнялись.
- Remote settings/branch protection: не изменялись.
