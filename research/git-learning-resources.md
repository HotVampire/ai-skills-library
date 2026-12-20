# Учебные ресурсы по Git, GitHub и инженерии репозиториев

**Проверено:** 20.12.2026\
**Принцип отбора:** сначала первоисточники и устойчивые учебные материалы, затем практические labs.

## 1. Git — база и внутренняя модель

1. **Pro Git book** — https://git-scm.com/book/en/v2\
   Бесплатная фундаментальная книга: основы, branching, remote workflows, internals и maintenance.
2. **Git Reference** — https://git-scm.com/docs\
   Канонический справочник по командам и опциям; использовать для точных эффектов и flags.
3. **Git Data Model** — https://git-scm.com/docs/gitdatamodel\
   Краткая формализация объектов, refs, index и reflogs.
4. **GitHub Skills** — https://skills.github.com/\
   Практические упражнения по GitHub collaboration workflows.
5. **Git LFS documentation** — https://git-lfs.com/\
   Использовать только если проект хранит большие binary assets.

Рекомендуемый порядок: object model → status/diff/index → commits → branches/merge/rebase → remotes → restore/revert/reset distinctions → reflog/fsck → bisect/worktree → attributes/LFS/hooks/signing.

## 2. GitHub

1. **GitHub Docs** — https://docs.github.com/\
   Репозитории, Issues, PR, reviews, permissions, settings, Actions и security.
2. **GitHub CLI manual** — https://cli.github.com/manual/\
   Справочник команд, auth status, repo/issue/pr/release/workflow/api.
3. **REST API** — https://docs.github.com/en/rest\
   Endpoint contracts, permissions, pagination, rate limits.
4. **GraphQL API** — https://docs.github.com/en/graphql\
   Schema, queries/mutations, cursor pagination.
5. **GitHub Actions** — https://docs.github.com/en/actions\
   Workflow syntax, events, runners, contexts, expressions, reusable workflows and security.

## 3. Безопасность и supply chain

- OpenSSF Scorecard: https://scorecard.dev/ — проектные security signals и checks.
- SLSA: https://slsa.dev/ — supply-chain levels/provenance.
- SPDX: https://spdx.dev/ — SBOM/license information standard.
- CycloneDX: https://cyclonedx.org/ — SBOM and VEX formats.
- GitHub secure use: https://docs.github.com/en/actions/reference/security/secure-use — actions pinning and token permissions.
- Gitleaks: https://github.com/gitleaks/gitleaks — secret detection.
- Trivy: https://trivy.dev/ — repo, dependency, IaC, container and SBOM scans.
- Semgrep: https://semgrep.dev/docs/ — static analysis with rule configuration.
- zizmor: https://zizmor.sh/ — GitHub Actions security analysis.

## 4. Developer tools

- pre-commit: https://pre-commit.com/ — hook manager; install hooks only after reviewing hook sources and agreeing local policy.
- Ruff: https://docs.astral.sh/ruff/ — Python linter/formatter.
- pytest: https://docs.pytest.org/ — Python test framework; unittest remains sufficient for smaller suites.
- mypy: https://mypy.readthedocs.io/ — gradual static typing.
- actionlint: https://github.com/rhysd/actionlint — workflow lint.
- Renovate: https://docs.renovatebot.com/ — dependency updates; check AGPL-3.0 repo license and operating model before adoption.
- Dependabot: https://docs.github.com/en/code-security/dependabot — hosted GitHub dependency update and alert features.

## 5. Практические упражнения

### Exercise A — inspect safely
Для существующего репозитория зафиксируй root, branch, HEAD, remotes, status, staged/unstaged diff, untracked files; объясни, что изменит каждая операция, но не меняй refs.

### Exercise B — branch and merge
Создай тестовую локальную историю в отдельной sandbox-папке: feature branch, два commit, merge conflict, resolution, test. Не используй рабочую папку пользователя.

### Exercise C — recovery
В изолированном disposable repo создай branch, несколько commits, затем смоделируй ошибочное перемещение ref. Восстанови объект через reflog; сравни с fsck и зафиксируй ограничения. Никогда не моделируй destructive reset на рабочем пользовательском проекте.

### Exercise D — PR workflow
Создай sandbox GitHub repository/branch только с разрешением; Issue, feature branch, PR, test checks, review и release — каждый этап отдельно.

### Exercise E — Actions security
Найди workflow с broad permissions, mutable actions refs, PR input interpolation, workflow_run/pull_request_target. Исправь в отдельной ветке, запусти actionlint и zizmor.

## 6. Как учиться эффективно

- Для каждой команды изучай: меняет ли она working tree, index, refs, remote или внешнюю систему.
- Тренируй команды в disposable repo, а не на единственной пользовательской копии.
- Различай документацию, tutorial и практический эксперимент.
- Сохраняй command + observed output + Git version + test evidence.
- Не запоминай один universal workflow: соблюдай policy конкретного проекта.

## 7. Учебный маршрут: Git и GitHub от основ до безопасного сопровождения

Маршрут рассчитан на самостоятельное изучение с практикой в отдельном disposable repository. Он не предполагает тренировку разрушающих команд на рабочем проекте.

| Этап | Темы | Практическое упражнение | Ожидаемый артефакт | Критерии оценки |
|---|---|---|---|---|
| 1. Модель данных | blob/tree/commit/tag, refs, HEAD, index, working tree | Создать sandbox repo, сделать 3 commits, изучить show/log/cat-file/status/diff | Схема объектов и короткий журнал наблюдений | Верно различает snapshot, refs, staging и файловое дерево |
| 2. Ветви и интеграция | branch, upstream, fetch, merge, rebase, cherry-pick, revert | Создать две локальные ветви, намеренно вызвать конфликт, разрешить его и сравнить merge/rebase/revert | Diff и граф истории до/после | Объясняет, какие commit IDs сохраняются/меняются, все tests проходят |
| 3. Recovery | reflog, fsck, restore/reset, stash, backup | Только в disposable repo найти потерянный commit и восстановить его в отдельной ветке | Recovery report с original/new SHA | Использует reflog до fsck, не запускает gc/prune, не теряет текущий state |
| 4. GitHub collaboration | Issues, PR, reviews, labels, milestones, CODEOWNERS, rulesets | Пройти tutorial/sandbox repository без изменения production проекта | Issue-to-PR workflow checklist | Умеет различать local Git и GitHub side effects, permissions и approvals |
| 5. Automation | Actions events, permissions, runners, artifacts, cache, secrets, SHA pinning | Исправить намеренно небезопасный workflow в disposable ветке | YAML + policy scan output | Минимальные permissions, full SHA pins, no unsafe event interpolation |
| 6. Security / Supply chain | secrets, dependencies, SBOM, Gitleaks/Trivy/Scorecard/zizmor | Сравнить локальный pattern scan и специализированные scanners на synthetic test data | Coverage matrix and findings report | Не выдаёт отсутствие alerts за доказательство безопасности; секреты тестовые и синтетические |
| 7. Maintenance | releases, versioning, changelog, backup, rollback, LFS, submodules | Подготовить release plan для sandbox project, без публикации package | Release checklist and rollback plan | Разделяет commit/tag/push/release/deploy |

### Оценка каждого этапа

- **Pass:** артефакт содержит ожидаемые доказательства, команды воспроизводимы, ограничения и побочные эффекты объяснены.
- **Needs review:** результат в основном верен, но отсутствует evidence или важный negative case.
- **Fail:** команда приводит к непредусмотренной потере данных, неверному пониманию Git refs/permissions или небезопасной automation.

### Ограничения текущей библиотеки

Этот курс описан как учебная программа, но упражнения в этой Phase не выполнялись. Проверки Git status, diff, fsck и workflow policy в рабочем проекте — не замена sandbox-экзамену по всем семи этапам.
