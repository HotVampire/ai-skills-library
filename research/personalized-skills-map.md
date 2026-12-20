# Персональная карта Skills для повторяющихся задач

**Основание:** доступная история и сохранённый контекст проектов, а также исходный Phase 2 brief. Это не полный экспорт всех диалогов пользователя; недоступные разговоры не считаются просмотренными.

| Повторяющаяся задача | Компетенции | Основные Skills | Инструменты | Специалисты | Автоматизация / ожидаемый результат |
|---|---|---|---|---|---|
| Университетские лабораторные | Работа по методичке, расчёты, код, соответствие варианту | rubric-driven-education, document-quality-check, qa-test-planning | PDF/document reader, Python/SymPy, Word/Excel | Education Specialist, Document Specialist, QA | Матрица требований, независимо проверенные расчёты и готовый отчёт |
| Практики и дневники | Извлечение требований, DOCX, оформление и пробелы в исходных данных | rubric-driven-education, document-quality-check, editorial-quality-review | Desktop Commander, Word/DOCX tooling | Education Specialist, Document Specialist, QA | Заполнение только подтверждённых полей, динамическое оглавление, отчёт проверки |
| Excel и расчётные таблицы | Формулы, финансовая логика, данные, контрольные суммы | document-quality-check, qa-test-planning | Excel, Python/openpyxl, LibreOffice если доступен | Finance Analyst, Document Specialist, QA | Повторяемая книга и независимая перепроверка формул |
| Python-проекты | Код, debugging, API, тесты, packaging | python-development, software-project-workflow, api-integration | Desktop Commander, Python, pytest, Git | Software Engineer, QA | Исправленный код, tests, diff и инструкции запуска |
| Web-приложения | UX, frontend/backend, API, responsive, security | web-development, ui-ux-design-critique, api-integration, software-project-workflow | Git, browser, IDE, test runner | Software Engineer, UI/UX Designer, QA | Реализованный сценарий, адаптивность, accessibility и тесты |
| GitHub и управление репозиторием | Git workflow, CI, branch discipline, catalogue generation | software-project-workflow, agent-skill-authoring, release-management | Git, GitHub connector, Desktop Commander | Software Engineer, Release/DevOps, QA | Чистый diff, предсказуемый commit, проверенный CI; push только с разрешения |
| VK-боты и сообщества | API, webhooks, база данных, модерация, release | python-development, api-integration, qa-test-planning, release-management | VK API, Python, PostgreSQL, Desktop Commander | Software Engineer, QA, DevOps, Security Reviewer | Тестируемые команды/события, миграции, резервная копия и runbook |
| Серверы и деплой | ОС, SSH, Docker, базы, backup, monitoring | desktop-commander-safe-operations, release-management, mcp-server-security-review | Desktop Commander, SSH, Docker, VPS | DevOps Engineer, Security Reviewer, QA | Повторяемый deploy plan, health checks и rollback |
| Бизнес-идеи и SaaS | Спрос, конкуренты, MVP, pricing, unit economics | research-audit, saas-validation, document-quality-check | Browser/search, Excel | Business Analyst, Research Lead, Finance Analyst | Проверенные источники, сценарная модель и дешёвые эксперименты |
| Маркетинг и продвижение | Аудитория, позиционирование, контент и каналы | saas-validation, editorial-quality-review, ui-ux-design-critique | Browser/search, analytics | Marketing Specialist, Business Analyst, UI/UX | План продвижения и измеримые гипотезы без выдуманных метрик |
| Дизайн | Пользовательские сценарии, UI, визуальная критика, handoff | ui-ux-design-critique, research-audit | Figma/Canva только при доступности | UI/UX Designer, Software Engineer, QA | Wireframes/spec, design tokens, проверенные состояния |
| Личные финансовые расчёты | Бюджет, cash flow, долг, сценарии и осторожное обращение с данными | document-quality-check, research-audit, qa-test-planning | Excel/Python | Finance Analyst, QA | Точный прогноз по заданным вводным, факты отделены от ожиданий |

## Повторяющиеся требования к качеству

- Следовать исходной методичке и образцам; не добавлять лишние элементы.
- Сохранять архитектуру, структуру и стиль существующего проекта.
- Делать конкретный артефакт, а не ограничиваться советами.
- Проверять расчёты, теги, структуру, формулы, сборку и tests.
- Не выдумывать измерения, факты, лицензии и источники.
- Разделять реально сделанное, проверенное и предложенное.
- Сравнивать альтернативы и обосновывать выбор.
- Делать текст естественным за счёт точности и редактуры, а не обхода детекторов.

## Самые полезные автоматизации

1. Генерация каталога Skills и agent-to-skill matrix из metadata.
2. Проверка методички по матрице «требование → доказательство → статус».
3. Повторяемый software pipeline: inspect → plan → implement → test → review → report.
4. Шаблоны Excel для контрольных расчётов и сценарных моделей.
5. Release checklist с backup, health check и rollback.
6. Реестр внешних решений с проверяемыми источниками и датами.

## Ограничения персонализации

Сведения агрегированы. Точные финансовые данные, пароли, номера счетов, частные сведения третьих лиц и другая чувствительная информация в репозиторий не переносятся.
