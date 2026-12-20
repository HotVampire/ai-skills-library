# Phase 3.1 — карта практического применения всех Skills

**Состояние:** план сформирован после повторного preflight и полного чтения 25 SKILL.md, 12 AGENT.md, 3 INTEGRATION.md, templates, docs, rules, scripts, tests и workflow.\
**Дата:** 20.12.2026.\
**Ограничения:** только локальная работа через Desktop Commander; no commit, push, merge, release, install or remote settings mutation.

## 1. Исходные границы

На старте этапа:
- main HEAD и origin/main: 33c37ca98b473509eec4023843501fdaa7d91190;
- 30 изменённых tracked files, 56 untracked files, 0 deleted;
- 80 status entries;
- 25 Skills, 12 role profiles, 3 integration records;
- existing Phase 2/3 changes retained without staging or commit.

Все карточки Skills прочитаны. Полный Agent Runtime для запуска каждого Skill недоступен/не задействуется: практическое применение ниже означает конкретную работу через доступные инструменты и независимые tests, а не инсценировку запуска 25 агентов.

## 2. Матрица применения

| # | Skill | Category / specialization | Applicability | Concrete task | Files / components | Dependencies | Practical verification | Priority |
|---:|---|---|---|---|---|---|---|---|
| 1 | task-intake | Core / scope and risk | Supporting | Зафиксировать ограничения, входное состояние, критерии приёмки, запреты и разделение локальной/удалённой работы | Phase 3.1 reports, Git baseline, AGENTS.md | Repository Quality Audit, Git Version Control | Preflight report, baseline SHA/status, final checklist | High |
| 2 | research-audit | Research / sources and due diligence | Direct | Проверить актуальный рынок Skills discovery/evaluation, официальные CLI/registry sources и корректно обновить product recommendation | research files, docs/research-backlog.md | SaaS Validation, MCP Server Security Review | Primary sources and as-of date; compare at least three solution types | Medium |
| 3 | document-quality-check | Office / DOCX-XLSX-PPTX | Not Applicable | В проекте нет Office deliverables. Markdown, JSON и source code не являются DOCX/XLSX/PPTX; не создавать искусственную книгу ради применения Skill | No Office files under repository | Editorial Quality Review handles Markdown, not Office QA | Repository inventory confirms no Office artifact is part of this phase | Low |
| 4 | software-project-workflow | Development / existing repo lifecycle | Direct | Сохранить предыдущие незакоммиченные изменения, провести минимальный refactor/test cycle и сопоставить actual state с prior report | Entire repository, Git status, scripts, tests, docs | Task Intake, Git Version Control, QA | Pre/post Git snapshots, tests and diff review | Critical |
| 5 | agent-skill-authoring | Core / reusable skill design | Direct | Усилить quality standard, validate compatibility/evidence metadata, add a repeatable scenario contract for every Skill | docs/skill-quality-standard.md, templates/SKILL.md, scripts/build_catalog.py, tests/ | Agent Evaluation, Editorial Quality Review | Schema checks and negative tests; do not promote any Skill automatically | High |
| 6 | orchestration-pattern-selection | Orchestration / role and skill routing | Direct | Исправить расхождения role matrix vs AGENT.md; добавить строгую проверку точного набора Skills, не создавая новые roles | agents/skills-matrix.md, AGENT.md files, tests | Task Intake, QA | Every agent row maps exactly to its declared skills/interactions | High |
| 7 | mcp-server-security-review | Security / MCP integrations | Supporting | Пересмотреть compatibility claims и scope у трёх integration cards; отделить MCP server from ChatGPT app/connector | integrations/**/INTEGRATION.md, docs/compatibility.md | Repository Security Audit, API Integration | Schema checks; unknown vs supported explicitly; no new MCP connection | High |
| 8 | agent-evaluation | QA / skills behavioral evaluation | Direct | Подготовить один reproducible smoke scenario per Skill with prompt, expected output, safety invariants and human review criteria | evaluations/skill-scenarios.json, tests/test_repository.py, docs/evaluation.md | Skill Authoring, QA | Every catalog Skill has exactly one well-formed scenario; behavioral execution remains planned/not_run | High |
| 9 | rubric-driven-education | Education / structured learning | Direct | Превратить Git learning resources into a staged self-study route with outcomes, exercises, expected evidence and safe sandbox boundaries | research/git-learning-resources.md, research/git-advanced-practices.md | Technical Calculation Check, Editorial Review | Learning outcomes map to an exercise and a checkable deliverable | Medium |
| 10 | editorial-quality-review | Writing / factual clarity | Direct | Сверить reports, backlog, README and compatibility docs for stale claims, inconsistent terminology and unsupported completion statements | README.md, docs/**, research/README.md, Phase 3 reports | Research Audit, Repository Quality Audit | Link scan + factual reconciliation with source-of-truth files | High |
| 11 | desktop-commander-safe-operations | DevOps / scoped local operations | Direct | Выполнить все repository reads/writes/tests только на разрешённом project path, с проверкой процесса и Git state | Local repository on ILLEGEAR-RAVEN | Git Version Control | Absolute path, preflight, exit codes, final Git status | Critical |
| 12 | python-development | Development / code quality | Direct | Исправить audit result model, YAML duplicate-key handling, improve tests and add zero-dependency catalog search CLI | scripts/audit_repo.py, scripts/build_catalog.py, scripts/search_catalog.py, tests/ | QA, Repository Quality Audit | Unit tests; Python compile; CLI behavior with filters and JSON output | High |
| 13 | web-development | Web / browser application development | Not Applicable | В текущем проекте нет frontend, web application or product UI requirement; explicitly do not create a website just to use this Skill | No frontend scope | UI/UX critique only informs existing developer interface, not a web implementation | Repository architecture confirms Markdown/CLI library; no web artifact requested | Low |
| 14 | api-integration | Development / API contracts | Supporting | Проверить read-only GitHub connector boundaries and integration metadata; document API limitations and error/access handling | integrations/apps/github-connector/INTEGRATION.md, docs/compatibility.md | GitHub Repository Management, Security Review | Read-only endpoint evidence; no GitHub mutations | Medium |
| 15 | qa-test-planning | QA / risk-based regression | Direct | Add negative and boundary tests for duplicate YAML keys, wrong role mapping, malformed evaluation cases, workflow permissions and search filters | tests/test_repository.py, scripts/** | Python Development, Agent Evaluation | Unit suite + explicit fail-case tests | Critical |
| 16 | ui-ux-design-critique | Design / discoverability and DX | Direct | Improve discoverability of 25 skills by searchable CLI, consistent category/index navigation and output useful to both human and automation | CATALOG.md generator, README.md, scripts/search_catalog.py | Editorial Review, Python | Example searches; text output and JSON output; filter tests | Medium |
| 17 | release-management | DevOps / release readiness | Supporting | Подготовить local-only release checklist, identify remote workflow remains stale and describe staged publication order without executing it | release-policy.md, phase 3.1 report, workflows | GitHub Actions, GitHub Repository Management | Checklist includes diff, tests, workflow, branch protections, rollback; no release action | High |
| 18 | saas-validation | Business / product and market hypothesis | Exploratory | Проверить, является ли общий публичный marketplace разумной целью; сравнить current discovery/install/evaluation landscape and recommend narrower positioning | Phase 3.1 project issues/report, research sources | Research Audit, UI/UX, Financial Modeling | Primary-source competitor matrix; distinguish observed facts from hypotheses | Medium |
| 19 | financial-modeling | Finance / maintenance economics | Supporting | Построить assumption-based time/cost model for personal, internal and public-service maintenance; avoid personal financial data or fabricated revenue | Phase 3.1 project issues/report | SaaS Validation, Technical Calculation Check | Formula reconciliation; assumptions explicitly labeled; no spend committed | Low |
| 20 | technical-calculation-check | Math / independent calculation | Direct | Independently reconcile counts, coverage, search results, test counts and maintenance scenarios | catalog/index.json, reports, audit script | Python Development, QA | Separate calculation and reconciliation; machine-readable assertions | High |
| 21 | git-version-control | Git / safe change and history management | Direct | Repeat preflight, preserve dirty tree, compare HEAD/upstream, validate diff and object database; no history mutation | Git main, origin/main, working tree | Task Intake, Desktop Commander | Branch/SHA/status, diff --check, fsck --full | Critical |
| 22 | github-repository-management | GitHub / collaboration governance | Supporting | Use read-only APIs to confirm remote main SHA/workflow and identify unknown branch protection/ruleset scope | HotVampire/ai-skills-library | API Integration, Security Review | Read-only metadata; 403/permission limitations reported explicitly | High |
| 23 | repository-quality-audit | Quality / whole repository | Direct | Expand full audit into explicit PASS/FAIL/WARNING/SKIPPED results, validate catalog, matrix, eval scenarios, configs, docs and tool coverage | scripts/audit_repo.py, tests, all project files | QA, Python, Editorial | Full audit exit code and per-check statuses | Critical |
| 24 | github-actions-engineering | DevOps / workflow security | Direct | Verify read-only permissions, full SHA pins, PR triggers, shell interpolation and absence of automatic commit/push | .github/workflows/*.yml, workflow tests | GitHub Repository Management, Security | YAML 1.2 parse, policy tests, actionlint SKIPPED if absent | Critical |
| 25 | repository-security-audit | Security / secrets and supply chain | Direct | Scan local text for configured secret patterns, assess histories/scanners not run, audit integration access claims and workflow risk | SECURITY.md, scripts/audit_repo.py, integrations, reports | MCP Review, GitHub Actions, Git | Pattern scan, policy checks, explicit SKIPPED for Gitleaks/Trivy/Semgrep/history | Critical |

## 3. Execution order

1. Baseline protection and repository inventory.
2. Architecture, Skills metadata, role matrix and integration-claim corrections.
3. Python audit/search implementation and structured evaluation test set.
4. Independent QA and security negative tests.
5. Documentation, UX, learning pathway, market and maintenance model.
6. Full local audit, Git checks and report reconciliation.

## 4. Execution states

- applied — concrete task and file/output changed;
- supporting — contributed to another deliverable or independent review;
- exploratory — produced a bounded research-based recommendation;
- not_applicable — a task was objectively absent.

Чтение файла не означает execution. Structural tests are not behavioral evaluation. A scenario file is not a completed LLM evaluation. No Skill is promoted from draft as a side effect of this phase.
