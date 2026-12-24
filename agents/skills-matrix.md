# Матрица агентов и Skills

Матрица показывает, какие Skills координатор может подбирать для профильной роли. Все 12 профилей — шаблоны ответственности, а не постоянно работающие процессы или 12 постоянно загруженных моделей.

## Правило динамической загрузки
1. Сначала использовать ID, display name и description для поиска релевантных компетенций.
2. Загружать полное содержимое только выбранных Skills.
3. Создавать экземпляр исполнителя только для конкретной задачи; уничтожать/освобождать его после завершения.
4. Не передавать специалисту чужие инструменты, секреты и весь общий каталог без необходимости.
5. Добавлять проверяющего только при достаточном риске или сложности.
6. Для high-risk инструментов сначала выбирать security reviewer и approval gate.
7. Не создавать отдельную роль/исполнителя, если задачу закрывает профиль software-engineer, DevOps, QA или security-reviewer.

## Матрица

| Профиль агента | Основные Skills | Условно подключаемые Skills |
|---|---|---|
| main-coordinator | task-intake, orchestration-pattern-selection | research-audit, agent-skill-authoring, agent-evaluation |
| research-lead | research-audit | agent-skill-authoring, agent-evaluation, saas-validation |
| software-engineer | software-project-workflow, python-development, git-version-control, repository-quality-audit | github-repository-management, web-development, api-integration, desktop-commander-safe-operations |
| qa-reviewer | document-quality-check, software-project-workflow, qa-test-planning, agent-evaluation | mcp-server-security-review, technical-calculation-check, repository-quality-audit, github-actions-engineering |
| document-specialist | document-quality-check | editorial-quality-review, rubric-driven-education, qa-test-planning |
| business-analyst | research-audit, saas-validation, financial-modeling | editorial-quality-review |
| ui-ux-designer | ui-ux-design-critique | research-audit |
| devops-engineer | software-project-workflow, desktop-commander-safe-operations, release-management, mcp-server-security-review | api-integration, git-version-control, github-actions-engineering, repository-security-audit |
| education-specialist | rubric-driven-education, document-quality-check, technical-calculation-check | research-audit, editorial-quality-review, qa-test-planning |
| finance-analyst | document-quality-check, financial-modeling | research-audit, qa-test-planning, editorial-quality-review |
| marketing-specialist | saas-validation, editorial-quality-review | research-audit, ui-ux-design-critique |
| security-reviewer | repository-security-audit, mcp-server-security-review | research-audit, software-project-workflow, github-repository-management, github-actions-engineering, agent-evaluation, release-management |

## Все Skills

| ID | Назначение |
|---|---|
| task-intake | Приём и декомпозиция задач |
| research-audit | Аудит внешних решений и источников |
| document-quality-check | Проверка DOCX/XLSX/PPTX |
| software-project-workflow | Работа с программным репозиторием |
| agent-skill-authoring | Создание и проверка Agent Skills |
| orchestration-pattern-selection | Выбор модели оркестрации |
| mcp-server-security-review | Аудит безопасности MCP |
| agent-evaluation | Тестирование Skills и агентов |
| rubric-driven-education | Учебные работы по методичке |
| editorial-quality-review | Редакторская проверка текста |
| desktop-commander-safe-operations | Безопасные локальные операции |
| python-development | Разработка Python |
| web-development | Web-разработка |
| api-integration | Проектирование и подключение API |
| qa-test-planning | Планирование тестирования |
| ui-ux-design-critique | Проектирование и критика UI/UX |
| release-management | Подготовка релиза и безопасный деплой |
| saas-validation | Проверка SaaS-гипотезы |
| financial-modeling | Финансовые модели и денежные потоки |
| technical-calculation-check | Технические расчёты и независимая проверка |
| git-version-control | Git, ветки, история, конфликты и восстановление |
| github-repository-management | GitHub Issues, PR, API, разрешения и collaboration |
| repository-quality-audit | Комплексная проверка структуры, кода, тестов и CI |
| github-actions-engineering | Проектирование и аудит GitHub Actions |
| repository-security-audit | Secrets, dependencies и software supply chain |
| mail-triage | Разбор ограниченной выборки писем по действиям, срокам и приоритету |
| email-to-apple-reminders | Преобразование подтверждённых действий из писем в предлагаемые напоминания |
| daily-reminders-planning | Распределение задач Reminders по доступному дню без дублирования событий Calendar |

## Контроль согласованности
- Названия Skills должны совпадать с metadata.id и именами папок.
- Профили ссылаются только на существующие Skills.
- Автоматическую проверку выполняет scripts/build_catalog.py.
- Матрица — обзорный документ; machine-readable источником остаются поля skills в AGENT.md.
- Новые Skills не означают автоматически, что все роли должны получать их в контекст.
