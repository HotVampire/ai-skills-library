# План исследования и backlog

**Исходный промт:** проектный бриф пользователя от 18.12.2026.\
**Последнее обновление:** 20.12.2026.
**Статус:** Phase 2 создала базовый каталог и исследовательские материалы. Локальный Phase 3 добавил Git/Repository Engineering и расширил read-only аудит. Внешняя проверка и полное security/tooling coverage остаются незавершёнными.

## Приоритеты

| ID | Направление | Что проверить | Приоритет | Статус |
|---|---|---|---|---|
| R-01 | Agent Skills и GitHub | Открытый формат, коллекции, лицензии и клиентская совместимость | S | partial_registry_created |
| R-02 | Оркестрация | OpenAI Agents SDK, LangGraph, CrewAI, Microsoft Agent Framework, PydanticAI, Agno, Google ADK | S | partial_comparison_created |
| R-03 | MCP и инструменты | Registry, servers, permissions и безопасное подключение | S | partial_registry_created |
| R-04 | Desktop Commander | Документация, операции, безопасные сценарии и failure modes | S | partial_current_session |
| R-05 | Разработка | Python, Web, API, GitHub и repository engineering | A | git_skills_and_rules_created; external_tooling_partial |
| R-06 | Office | DOCX, XLSX, PPTX, формулы, шаблоны и файловые инструменты | A | partial_internal_skill_and_candidates |
| R-07 | QA и безопасность | Tests, E2E/API/performance/security, code review, evals | A | expanded_repository_tests; external_scanners_not_installed |
| R-08 | DevOps | Windows/Linux, Docker, VPS, CI/CD, monitoring, backup, deploy | A | read_only_workflow_hardening; broader_ops_partial |
| R-09 | Дизайн | UI/UX, Figma, Canva, image generation, SVG, 3D, motion | A | partial_design_skill_and_candidates |
| R-10 | Бизнес и маркетинг | SaaS, market research, PM, monetization and growth | A | partial_saas_validation_created |
| R-11 | Образование и финансы | Методички, лабораторные, технические расчёты и Excel | A | partial_education_and_document_skills |
| R-12 | Научные исследования | Multi-agent systems, evaluation, reasoning, human-AI interaction | B | partial_papers_reviewed |
| R-13 | Тексты | NLG, editorial review, readability | B | partial_editorial_skill_created |
| R-14 | Персональная карта | Повторяющиеся задачи, инструменты и требования | B | initial_map_created |

## Phase 3 — Git & Repository Engineering

### Выполнено локально
- Добавлено 5 переносимых Skills: Git Version Control, GitHub Repository Management, Repository Quality Audit, GitHub Actions Engineering, Repository Security Audit.
- Создано 6 общих repository rules.
- Обновлена skills matrix и 4 профильных роли; новые профили не создавались.
- Добавлены 7 исследовательских документов Git/GitHub/tooling и учебных ресурсов.
- CI переведён на read-only permissions; автоматические commit/push убраны; Actions закреплены по full SHA.
- scripts/audit_repo.py получил --full: JSON/YAML, Python syntax, workflow policy, rules presence, unit tests и tool availability.
- Добавлены тесты для новых Skills, rules и workflow safety.
- Каталог теперь содержит 25 Skills, 12 profiles, 3 integrations.

### Осталось
- Установить/запустить специализированные scanners после отдельного согласования: Gitleaks или Trivy; actionlint и zizmor; Ruff.
- Проверить GitHub repository settings, branch rules, security features и действующие account permissions через read-only API, если endpoint/permissions это позволяют.
- Провести практические тесты Git recovery/merge конфликтов только в disposable sandbox repository.
- Провести внешний Agent Skills validator.
- Отдельно проверить upstream licenses/versions всех runtime dependencies и third-party GitHub Actions в реальном GitHub workflow.
- Сравнить Single-Agent и Multi-Agent на идентичном task set; ручной аудит Skills не заменяет runtime evaluation.


## Phase 3.1 — Full Skills Application & Project Optimization

**Дата:** 20.12.2026.
**Статус:** локальная проработка выполнена; все 25 Skills прочитаны и получили индивидуальные execution-result строки. Behavioral execution через отдельный Agent Runtime не проводился; все 25 evaluation scenarios имеют not_run.

### Выполненные улучшения
- Unified audit model: PASS / FAIL / WARNING / SKIPPED, JSON output.
- YAML 1.2 strict parsing, duplicate YAML/JSON key rejection.
- Agent Skills and integration compatibility validation.
- Exact role-to-Skill Matrix validation.
- One reproducible smoke scenario designed for each Skill.
- Offline catalogue search CLI and README usage path.
- Skill quality lifecycle reviewed/tested/verified with evidence requirements.
- Git learning curriculum, maintenance effort estimate and SaaS positioning analysis.
- 21 unit tests; full local audit and Git checks passed.

### Deliverables
- research/phase-3.1-skills-execution-plan.md
- research/phase-3.1-skills-execution-results.md
- research/phase-3.1-project-issues.md
- research/phase-3.1-security-results.md
- research/phase-3.1-full-skills-optimization-report.md

### Remaining blockers
- Remote GitHub still has automatic catalogue commit/push workflow; local corrected workflow not published.
- Branch protection/rulesets require manual administrator review; API access is limited.
- Gitleaks/Trivy/Semgrep/actionlint/zizmor/skills-ref not installed; specialized scans skipped.
- No behavioral Agent Runtime executions; scenario set remains not_run.
- Product interviews/usage tests not conducted; market validation is exploratory only.

## Следующие задачи Phase 2/3

### S — завершить core и infrastructure
- Провести practical evaluation основных внутренних Skills на безопасных тестовых задачах.
- Глубже проверить Desktop Commander permissions и failure modes без расширения доступа.
- Провести sandbox audit MCP candidates только после разрешения на установку/запуск.
- Проверить клиентскую совместимость Agent Skills отдельно для конкретных agent runtimes.

### A — расширить специальности
- Python: FastAPI/Django/Flask, asyncio, pandas, numpy, scipy, sympy, packaging.
- Web: React/Next/Vue, Node, auth, databases, SEO, performance and accessibility.
- Bots/platforms: VK, Telegram, Discord, payments, PWA and mobile.
- Office: python-docx, OpenPyXL, VBA, Power Query, PDF rendering, LibreOffice, ГОСТ.
- QA: Playwright, Selenium, Postman, API, performance and security.
- DevOps: Linux/Windows administration, Docker/Compose, Nginx, PostgreSQL, Redis, backup/monitoring.
- Design: Figma, Canva, motion, SVG, 3D, image generation and design QA.
- Business/Finance: customer interviews, pricing experiments, unit economics, tax/accounting caveats.

### B — исследования
- Научные публикации про multi-agent systems, evaluation and human-AI interaction.
- Natural Language Generation, stylometry and writing evaluation literature.
- Математические/технические Skills по SymPy, SciPy, NumPy и MATLAB-like tools.
- Глубокие альтернативы orchestration and memory.

## Протокол исследования

1. Сформулировать типовые задачи и требования.
2. Собрать кандидатов с приоритетом первоисточников.
3. Разделить Skills, profiles, MCP, plugins, CLI и frameworks.
4. Удалить дубликаты и устаревшие проекты только после доказательства и согласования.
5. Сравнить альтернативы и проверить состояние проекта на дату исследования.
6. Проверить license, pricing, installation, compatibility, permissions и security.
7. Практически тестировать только там, где это безопасно и разрешено.
8. Создать самостоятельные Skills; не копировать защищённые материалы.
9. Запустить генерацию и тесты; записать остаточные ограничения.

## Критерии завершения

Направление считается исследованным, когда охвачены важные категории и альтернативы; у кандидатов есть первоисточники; метрики/лицензии датированы; бесплатные и платные модели разделены; совместимость проверена для конкретной среды; выводы содержат ограничения; каталог проходит локальные и CI-проверки.

## Ограничения

Внешние программы/MCP не устанавливались в рамках Git Engineering. Gitleaks, Trivy, Semgrep, actionlint, zizmor, Ruff, pytest, mypy, pre-commit и gh не обнаружены локально. GitHub Actions внешне не запускались, commit/push и remote settings не изменялись. Локальные mock/manual checks не являются подтверждением внешней интеграции или полного security review.
