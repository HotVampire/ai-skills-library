# Сравнение инструментов Git и repository engineering

**Срез GitHub API:** 20.12.2026 UTC. Метрики — snapshot активности/популярности, не оценка качества. Лицензия указана по GitHub repository metadata; отдельные пакеты/rules/assets требуют самостоятельной проверки.

## 1. Доступность на ILLEGEAR-RAVEN

| Инструмент | Локальный статус | Назначение |
|---|---|---|
| Git | 2.56.0.windows.4 — доступен | Основной VCS |
| Git LFS | git-lfs.exe найден | Большие файлы через LFS |
| GitHub CLI (gh) | не найден | GitHub из terminal |
| actionlint | не найден | GitHub Actions lint |
| zizmor | не найден | Security lint для Actions |
| Gitleaks | не найден | Secret detection |
| Ruff | не найден | Python lint/format |
| pytest | не найден | Python test runner |
| mypy | не найден | Static typing |
| pre-commit | не найден | Управление local hooks |
| Trivy | не найден | Vulnerability/misconfiguration/secret/SBOM scan |
| Semgrep | не найден | Static code analysis |

В .venv есть PyYAML 6.0.5; unit tests основаны на unittest. Отсутствие отдельного tool не означает, что аналогичная проверка уже выполнена другим средством.

## 2. Инструменты и GitHub API snapshot

| Проект | License metadata | Stars / forks | Last push (UTC) | Роль / вывод |
|---|---|---:|---|---|
| pre-commit/pre-commit | MIT | 15,742 / 1,086 | 2026-12-11 | Framework для multi-language hooks; установка меняет Git hooks в рабочем repo |
| pre-commit/pre-commit-hooks | MIT | 6,769 / 798 | 2026-11-04 | Библиотека готовых hooks, не заменяет тесты |
| ossf/scorecard | Apache-2.0 | 5,948 / 830 | 2026-12-18 | Сигналы supply-chain posture, не certification |
| renovatebot/renovate | AGPL-3.0 | 23,574 / 3,550 | 2026-12-20 | Dependency update automation; учитывать license и hosted/self-hosted model |
| dependabot/dependabot-core | MIT | 5,911 / 1,642 | 2026-12-20 | Открытая core logic; GitHub-hosted functionality — отдельный продукт |
| aquasecurity/trivy | Apache-2.0 | 41,225 / 1,103 | 2026-12-18 | Vulnerability, misconfiguration, secret, license, SBOM scanning |
| gitleaks/gitleaks | MIT | 31,957 / 2,488 | 2026-12-09 | Secret detection в файлах и истории; upstream README указывает feature-complete статус, требуется проверка maintenance/release status перед внедрением |
| semgrep/semgrep | LGPL-2.1 metadata | 18,390 / 1,252 | 2026-12-18 | Static analysis по patterns/rules; коммерческие функции и правила могут отличаться |
| astral-sh/ruff | MIT | 52,064 / 2,881 | 2026-12-20 | Python linter/formatter, способен заменить несколько отдельных tools |
| pytest-dev/pytest | MIT | 14,942 / 3,909 | 2026-12-20 | Fixtures/parametrized tests; для текущего малого suite unittest достаточен |
| python/mypy | NOASSERTION | 20,776 / 3,515 | 2026-12-20 | Static type checker; SPDX не получен из GitHub API, license нужно проверить отдельно |
| DetachHead/basedpyright | NOASSERTION | 3,679 / 141 | 2026-12-20 | Type checker; license metadata также требует отдельной проверки |
| rhysd/actionlint | MIT | 4,501 / 314 | 2026-07-16 | GitHub Actions syntax/semantic lint |
| zizmorcore/zizmor | MIT | 7,355 / 306 | 2026-12-19 | Static security analysis Actions |
| github/super-linter | MIT | 160 / 33 | 2026-11-09 | Bundled linters; может дублировать отдельные проверки |
| MegaLinter | не подтверждено | — | — | Большой multi-linter; для небольшого проекта может быть избыточен |

Stars/forks/push dates — данные GitHub API snapshot, не оценка качества и не доказательство безопасности. NOASSERTION означает отсутствие заявленного SPDX в API, а не автоматически отсутствие лицензии.

## 3. Выводы по категориям

### Git и Git LFS
Git и Git LFS доступны. Для Markdown/Python библиотеки LFS сейчас не требуется; tracking rules и storage usage отдельно не проверялись.

### GitHub CLI / API
gh локально не найден. Подключённый GitHub app внутри ChatGPT и локальный CLI — разные credential boundaries. Для будущей автоматизации предпочтителен GitHub App с repository-specific permissions и короткоживущими tokens. API integration требует pagination, rate-limit handling, conditional requests, retries and idempotency.

### Python quality
Ruff выглядит наиболее рациональным первым кандидатом: lint и format в одном инструменте. Pytest не нужен только ради текущих 6 unittest tests; добавить его стоит при росте fixtures и integration tests. mypy/basedpyright — только при согласованной typing policy.

### GitHub Actions
actionlint проверяет workflow syntax/expressions; zizmor дополняет security analysis. YAML parse не заменяет ни один из них. SHA pinning, permissions и untrusted PR context всё равно требуют code review.

### Security
Gitleaks — специализированный secrets scanner. Trivy шире, но тяжелее. Semgrep зависит от языка и активного rule set. Scorecard — posture signals, а не source audit. Не устанавливать все средства одновременно.

### Dependency updates
Dependabot и Renovate решают похожую задачу. Выбрать один основной процесс для одинаковой ecosystem, чтобы не плодить PR. Учитывать AGPL-3.0 у Renovate и текущую модель эксплуатации.

## 4. Рекомендуемый набор для AI Skills Library

Сейчас:
- оставить Git + Git LFS (LFS пока не нужен);
- оставить PyYAML и unittest как минимальную базу;
- использовать существующие проверки структуры, metadata, refs, generated files, links и ограниченный pattern scan;
- убрать автоматический commit/push из CI;
- закрепить third-party Actions полным SHA.

Кандидаты после отдельного согласования:
1. Ruff — один Python lint/format tool.
2. actionlint + zizmor — CI workflow validation/security.
3. Gitleaks или Trivy — security scanning после оценки false positives и private repository policy.
4. Dependabot (или Renovate) — dependency automation, не оба по умолчанию.
5. Scorecard — posture review, если доступен применимый режим для приватного репозитория.

Ни один из дополнительных CLI-инструментов не устанавливался и не запускался в рамках этого этапа.

## 5. Источники
- GitHub API repositories endpoint: https://docs.github.com/en/rest/repos/repos
- pre-commit: https://pre-commit.com/
- OpenSSF Scorecard: https://scorecard.dev/
- Renovate: https://github.com/renovatebot/renovate
- Dependabot: https://github.com/dependabot/dependabot-core
- Trivy repository scan: https://trivy.dev/docs/latest/guide/target/repository/
- Gitleaks: https://github.com/gitleaks/gitleaks
- Semgrep: https://semgrep.dev/docs/
- Ruff: https://docs.astral.sh/ruff/
- pytest: https://docs.pytest.org/
- mypy: https://mypy.readthedocs.io/
- actionlint: https://github.com/rhysd/actionlint
- zizmor: https://zizmor.sh/
- GitHub Super Linter: https://github.com/super-linter/super-linter
