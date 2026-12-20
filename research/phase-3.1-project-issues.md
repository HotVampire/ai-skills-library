# Phase 3.1 — проблемы проекта и рекомендации

**Дата:** 20.12.2026\
**Статус:** findings сформированы по локальному аудиту Phase 3.1. Указанные улучшения в текущей Phase внесены локально; commit/push не выполнялись.

## 1. Реестр находок

| ID | Приоритет | Finding | Затронутые файлы | Ответственная компетенция | Результат / решение | Проверка |
|---|---|---|---|---|---|---|
| P31-01 | High | Audit раньше не различал PASS / WARNING / SKIPPED; пропуск инструмента мог смешиваться с общим PASS | scripts/audit_repo.py, tests/test_repository.py | Repository Quality Audit, QA Test Planning, Python Development | Внедрён CheckResult/AuditReport с 4 статусами и --json | Unit tests; полный audit даёт 12 PASS, 2 WARNING, 13 SKIPPED, 0 FAIL |
| P31-02 | High | YAML 1.1 parser может интерпретировать GitHub key on как boolean; повторные mapping keys могли молча перезаписываться | scripts/repo_validation.py, scripts/build_catalog.py, audit, tests | Python Development, QA, GitHub Actions Engineering | Добавлен YAML 1.2 SafeLoader и strict duplicate-key detection для YAML и JSON | Тесты для on, yes/no и дубликатов; full audit |
| P31-03 | High | Skills Matrix проверяла наличие ID в тексте, но не точный состав связей профиля; таблица не совпадала с AGENT.md | agents/skills-matrix.md, scripts/audit_repo.py, tests | Orchestration, Agent Skill Authoring, QA | Матрица синхронизирована; проверяется точное множество Skill IDs для каждой из 12 ролей | Тест точного mapping; check_agent_matrix() |
| P31-04 | High | Пять новых Skills имели пустую compatibility_matrix; integration cards некорректно намекали, что любые ChatGPT apps — MCP-compatible | 5 SKILL.md, 3 INTEGRATION.md, docs/compatibility.md, build_catalog.py | MCP Server Security Review, API Integration, Skill Authoring | Заполнены 6 compatibility dimensions; GitHub/TinyFish mcp_client=not-applicable; Desktop Commander=partial | Builder validates exact dimensions; full audit |
| P31-05 | Medium | Не было локального поиска по каталогу, кроме просмотра CATALOG.md и JSON | scripts/search_catalog.py, README.md, tests | UI/UX Design Critique, Python Development | Создан zero-dependency CLI: keyword, kind, category, status, tag, limit, JSON, categories | Реальный CLI invocation возвращает 6 результатов по GitHub |
| P31-06 | High | Не было системного набора сценариев для каждой компетенции | evaluations/skill-scenarios.json, docs/evaluation.md, tests | Agent Evaluation, QA, Skill Authoring | Добавлено 25 индивидуальных smoke scenarios с expected output, criteria и safety invariants | Coverage test: exactly one per Skill; все execution_status=not_run |
| P31-07 | Medium | Evidence/status lifecycle не разделял содержательный review, реальное выполнение сценария и verified | docs/skill-quality-standard.md, docs/evaluation.md, build_catalog.py | Agent Skill Authoring, Agent Evaluation | Добавлены reviewed/tested/verified критерии, evidence schema/date validation | Builder rejects invalid evidence/date/status; no existing status promoted |
| P31-08 | Medium | Catalog builder не валидировал часть tags, ISO dates, integration compatibility/security metadata | scripts/build_catalog.py, repo_validation.py, tests | Python Development, Repository Quality Audit | Добавлена strict validation compatibility, priority, tags, security metadata, dates and evidence | Build + 21 unit tests |
| P31-09 | Medium | README не показывал короткий сценарий поиска и разницу между каталогом, CLI и audit | README.md, docs/catalog-generation.md | UI/UX Design Critique, Editorial Quality Review | Добавлены quick-start search и примеры machine-readable JSON/audit | CLI smoke check and README link audit |
| P31-10 | Medium | Git учебные материалы не содержали измеримых learning outcomes и assessment rubric | research/git-learning-resources.md | Rubric-driven Education, Technical Calculation Check | Добавлен 7-stage learning route и безопасные упражнения на disposable repo | Документарная проверка; упражнения ещё не выполнены |
| P31-11 | Medium | Не было оценки поддержки/maintenance effort; риски публичного marketplace не сопоставлялись с текущим рынком | этот отчёт, Phase 3.1 main report | SaaS Validation, Financial Modeling, Research Audit | Создан assumption-based time model и рекомендация не строить общий marketplace до validation | Арифметика показана ниже; market sources приведены |
| P31-12 | High | Удалённый main содержит прежний catalog-update.yml с contents: write и автоматическими git commit/push; локальная версия уже read-only | remote .github/workflows/catalog-update.yml; local equivalent | GitHub Actions Engineering, GitHub Repository Management, Release Management | Remote зафиксирован как unresolved blocker; не запускать вручную; локальные изменения не публиковать | GitHub read-only fetch 20.12.2026; remote main SHA совпадает с baseline |
| P31-13 | Medium | Branch rules/protection не подтверждены доступными read-only scopes | GitHub repository settings | GitHub Repository Management, Security Review | Не менять settings; рекомендовать ручную проверку в UI | Branch metadata ранее protected=false; rulesets list пуст; detailed protection API 403 |
| P31-14 | Medium | Specialized security tools не доступны на устройстве | local environment, audit report | Repository Security Audit, Desktop Commander | Запуски marked SKIPPED; не устанавливались без разрешения | audit SKIPPED: Gitleaks, Trivy, Semgrep, actionlint, zizmor и др. |
| P31-15 | Medium | Полный поведенческий тест 25 Skills через отдельный runtime не выполнялся | evaluations/skill-scenarios.json, reports | Agent Evaluation, Orchestration | Сценарии составлены; результаты честно not_run; статусы Skills не повышены | Scenario structure test; runtime execution remains open |
| P31-16 | Low | Разные compatibility concepts могли смешиваться | docs/compatibility.md, integration cards, README | Editorial Quality, MCP Security Review | Уточнены definitions Skill/MCP/connector/runtime и scope of evidence | YAML builder and matrix check; documentation link check |
| P31-17 | Low | Developer onboarding не показывал безопасную последовательность изменения каталога и CI | CONTRIBUTING.md, docs/catalog-generation.md | Documentation/Editorial, Repository Workflow | Обновлены команды поиска, strict audit, lifecycle и permissions | Markdown link audit, 21 tests |

## 2. Market/product validation (Exploratory)

### What already exists

| Solution | Verified scope from public source | Implication for AI Skills Library |
|---|---|---|
| SkillsMP | Large public SKILL.md directory with keyword search, categories, creators/occupations and API/MCP discovery. The service says its listings are not individual test results or a safety certification. | Generic public catalogue/search is not a strong unique differentiator; quality gates and source review are still needed. |
| Vercel Skills CLI / skills.sh | Discovery, installation, use without installation, project/global scopes, sync, list, update, lock/restore and security audit prompts. | Installing/managing packages is already an ecosystem function; our local CLI is intentionally only a read-only catalogue search, not a competing package manager. |
| SkillNet | Positions itself as lifecycle infrastructure: discovery, installation, creation, evaluation, analysis, routing, local UI and SDK. | Generic discovery+evaluation+routing platform is also an existing category; avoid duplicating the whole product. |
| Official MCP Registry | Separate registry for MCP servers and protocol ecosystem. | Do not mix Skill discovery with server discovery; they have different objects and trust requirements. |

Sources:
- SkillsMP: https://skillsmp.com/ and https://skillsmp.com/agent-skills
- Vercel CLI: https://github.com/vercel-labs/skills and https://vercel.com/docs/agent-resources/skills
- SkillNet: https://github.com/zjunlp/SkillNet
- MCP Registry: https://github.com/modelcontextprotocol/registry

Sources were reviewed on 20.12.2026. Public directory size, feature pages and repository READMEs are vendor/maintainer claims, not independently audited quality metrics.

### Positioning recommendation

Do not turn this private repository into a public marketplace or SaaS at this phase.

A more defensible next experiment is a **local-first/private knowledge and workflow library** with:
- reusable task Skills and role templates;
- explicit rules, tools and permission boundaries;
- machine-readable discovery/routing;
- source evidence and compatibility scope;
- per-Skill evaluation scenarios and test results;
- private/customer-specific content without automatic publication;
- exportability across runtimes.

Potential users to validate: solo developers who maintain recurring workflows; small technical teams with internal procedures; consultants who need reusable private playbooks; educators with checked task workflows. These are hypotheses, not proven customer segments.

### Cheap validation before product development

1. Conduct 5–8 interviews or task walkthroughs with people who already use coding/office agents; no paid campaign.
2. Ask each participant to find, adapt and reuse one relevant Skill in a real task.
3. Measure time-to-find, successful completion, unsafe/unsupported claims and whether they would reuse it.
4. Compare local library vs public directory/CLI; learn whether private evidence and role routing solve a distinct pain.
5. Only consider a hosted product after repeated usage, willingness to pay and operational requirements are demonstrated.

No user interviews, landing page, payment system or product deployment were performed in Phase 3.1.

## 3. Maintenance effort model (Financial Modeling + Technical Calculation Check)

This is a transparent **time estimate**, not a financial forecast. It contains no revenue, prices, hourly rates or personal financial data.

Formula:
- quarterly hours = (25 Skills × minutes per Skill + project-wide review minutes) ÷ 60;
- annual hours = quarterly hours × 4 review cycles.

| Scenario | Minutes per Skill | Project-wide review per quarter | Quarterly total | Annual total |
|---|---:|---:|---:|---:|
| Light | 5 | 60 min | 3.08 h | 12.33 h |
| Base | 10 | 180 min | 7.17 h | 28.67 h |
| Deep | 20 | 360 min | 14.33 h | 57.33 h |

Calculation:
- Light: (25×5 + 60) / 60 = 185/60 = 3.0833 hours; annual ×4 = 12.3333 hours.
- Base: (25×10 + 180) / 60 = 430/60 = 7.1667 hours; annual ×4 = 28.6667 hours.
- Deep: (25×20 + 360) / 60 = 860/60 = 14.3333 hours; annual ×4 = 57.3333 hours.

The model excludes new Skill authoring, framework changes, external integration re-certification, incidents and major migrations. The minutes are assumptions for capacity planning, not measured productivity. Recalculate when the actual maintenance history is available.

## 4. Not Applicable decisions

- Document Quality Check: no DOCX/XLSX/PPTX artifact is being created or changed in this phase. Markdown/YAML/JSON are handled by editorial and repository quality checks; generating a fake spreadsheet would not add value.
- Web Development: no user requirement for a web application or frontend exists. Searchability was solved with a local CLI; building a web UI solely to use the Skill would add unnecessary dependencies and deployment surface.

## 5. Open decisions

1. Remote publication of read-only workflows remains blocked pending explicit owner permission.
2. Admin UI review of branch protection/rulesets remains required.
3. Specialist scanners require separate installation/approval decision.
4. Behavioral evaluation in one or more target runtimes remains not_run.
5. Product-market validation requires real users and task observation.
6. Maintenance estimate should be recalibrated from actual review logs.
