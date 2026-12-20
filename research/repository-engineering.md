# Инженерия программных репозиториев

**Проверено:** 20.12.2026\
**Назначение:** систематизировать проектные практики от структуры исходников до релиза.

## 1. Структура репозитория

Структура должна следовать архитектуре и developer workflow, а не моде. Как правило, в корне держат минимальный набор:
- README и LICENSE/NOTICE — описание, запуск, права использования;
- CONTRIBUTING и CODE_OF_CONDUCT — если есть внешние контрибьюторы/сообщество;
- SECURITY — правила раскрытия уязвимостей и безопасной эксплуатации;
- CHANGELOG или Release Notes — когда пользователям важно видеть изменения;
- .github/workflows, issue/PR templates, CODEOWNERS — по нужде;
- src/ или package dirs, tests/, docs/, config/examples/ — по структуре проекта;
- manifests и lockfiles — по пакетному менеджеру.

Не добавляй файл «по чек-листу» без потребителя и процесса поддержки. В маленьком репозитории может быть достаточно README, CONTRIBUTING, SECURITY, CI и нескольких исходных каталогов.

## 2. Архитектурная документация и ADR

- README отвечает: что это, зачем, как установить/запустить/проверить, как внести вклад, какие ограничения.
- Architecture overview описывает модули, границы, зависимости и ключевые потоки.
- ADR фиксирует контекст, решение, альтернативы, последствия и статус.
- CONTRIBUTING описывает безопасный процесс изменения, тестов и review.
- SECURITY объясняет reporting channel, threat boundaries, secret policy и supported versions.
- API docs и schemas нужны там, где есть потребители контракта.

Документация должна соответствовать реальным scripts/config, а примеры — запускаться. Генерируемые индексы не редактируют вручную.

## 3. Versioning и commit conventions

Semantic Versioning (MAJOR.MINOR.PATCH) уместен для публичного API/контракта: MAJOR — несовместимые изменения; MINOR — совместимые функции; PATCH — обратимо-совместимые исправления. Если project type не имеет публичного API, не навязывай SemVer только ради формата.

Conventional Commits (feat, fix, docs, refactor, test, build, ci, chore, perf, revert, optional scope and breaking marker) помогают генерировать changelog и версию, если команда действительно стандартизовала их. Не переписывай старую историю ради формального единообразия.

## 4. Branching strategies

- GitHub Flow: короткоживущие feature branches + PR в main; проста для малой команды.
- Trunk-based development: небольшие частые изменения в trunk с короткими branches и сильным CI.
- Git Flow: выделенные develop/release/hotfix branches; полезен в некоторых release trains, но увеличивает bookkeeping.
- Monorepo/multirepo — выбор по shared dependencies, ownership, release cadence и access controls, не по трендам.

Для solo developer часто достаточно GitHub Flow / коротких локальных веток и понятной main CI.

## 5. Dependencies и reproducibility

- Manifests описывают direct dependencies; lockfiles фиксируют resolution/transitive versions.
- Разделяй runtime и dev dependencies.
- Обновления проводи небольшими группами с review changelog, breaking changes и тестов.
- Зависимости должны иметь понятный источник, license и supported Python/OS.
- Не добавляй несколько конкурирующих linters/test frameworks, если один инструмент закрывает задачу.
- Reproducible build требует фиксированных inputs, инструментов, environment и build process; lockfile только часть гарантии.
- SBOM (CycloneDX/SPDX) описывает состав компонентов, но не доказывает отсутствие уязвимостей.

## 6. Quality gates

На уровне PR обычно полезны:
1. parse/build/syntax;
2. unit tests;
3. integration tests, если есть сервисы;
4. formatting/lint/type checks для используемого языка;
5. dependency/security scans со зрелой политикой triage;
6. link/docs validation;
7. review;
8. artifact/build smoke test.

В локальной среде и CI должны быть повторяемые команды. Порог coverage не следует увеличивать без оценки пользы; важнее тестировать критичные behaviors и regressions.

## 7. Technical debt и maintenance

Регулярно проверяй unused dependencies, stale branches, unmaintained actions, docs drift, generated files, oversized binaries, stale lockfiles, migration gaps and unresolved security advisories. Отмечай debt с owner, impact, effort и условиями устранения. Не смешивай maintenance с большим feature PR.

## 8. Релизы и публикация

Релиз должен иметь:
- проверенную версию/tag;
- notes и known limitations;
- артефакты с понятным происхождением;
- проверенные migrations/rollback plan;
- health checks для deployed services;
- подтверждение владельца на внешний publish/deploy.

Commit, push, merge, release, package publishing и deployment — разные side effects с отдельными разрешениями.

## 9. Источники

- GitHub Docs: https://docs.github.com/
- Pro Git: https://git-scm.com/book/en/v2
- Semantic Versioning 2.0: https://semver.org/
- Conventional Commits: https://www.conventionalcommits.org/
- pre-commit: https://pre-commit.com/
- OpenSSF Scorecard: https://scorecard.dev/
- SPDX: https://spdx.dev/
- CycloneDX: https://cyclonedx.org/
- SLSA: https://slsa.dev/
