# План исследования и backlog

**Исходный промт:** проектный бриф пользователя от 18.12.2026.  
**Статус:** создана архитектура и базовые внутренние методики. Внешний обзор рынка ещё не выполнен. Этот файл не выдаёт запланированное исследование за завершённое.

## Приоритеты

| ID | Направление | Что проверить | Приоритет | Статус |
|---|---|---|---|---|
| R-01 | Agent Skills и GitHub | Официальный формат, awesome lists, специализированные репозитории и альтернативы | S | not_started |
| R-02 | Оркестрация | OpenAI Agents SDK, LangGraph, CrewAI, AutoGen, Semantic Kernel, PydanticAI, Agno, Google ADK | S | not_started |
| R-03 | MCP и инструменты | MCP servers, clients, resources, prompts, tools, permissions и бесплатность | S | not_started |
| R-04 | Desktop Commander | Документация, доступные операции, безопасность, локальные сценарии, расширения | S | partial_current_session |
| R-05 | Разработка | Web, Python, backend, frontend, bots, SaaS, GitHub Actions | A | not_started |
| R-06 | Office | DOCX, XLSX, PPTX, формулы, шаблоны, файловые инструменты | A | not_started |
| R-07 | QA и безопасность | E2E/API/performance/security, code review, evals, prompt injection | A | not_started |
| R-08 | DevOps | Windows/Linux, Docker, VPS, CI/CD, monitoring, backup, deploy | A | not_started |
| R-09 | Дизайн | UI/UX, Figma, Canva, image generation, SVG, 3D, motion | A | not_started |
| R-10 | Бизнес и маркетинг | SaaS, market research, PM, monetization, marketing and growth | A | not_started |
| R-11 | Образование и финансы | методички, лабораторные, технические расчёты, Excel, финансовый анализ | A | not_started |
| R-12 | Научные исследования | multi-agent systems, evaluation, reasoning, human-AI interaction | B | not_started |
| R-13 | Тексты | natural language generation, editorial review, stylometry, readability | B | not_started |
| R-14 | Персональная карта | повторяющиеся задачи, инструменты, требования и автоматизация | B | partial_available_context |

## Протокол исследования каждого направления

1. Сформулировать типовые задачи и требования к результату.
2. Собрать широкий список кандидатов с приоритетом первоисточников.
3. Удалить дубликаты и проекты, которые не соответствуют определению Skill/инструмента.
4. Сравнить альтернативы и проверить состояние проекта на дату исследования.
5. Проверить license, pricing, installation, compatibility, permissions и security.
6. Провести практический тест, если это безопасно и возможно.
7. Создать карточки для выбранных кандидатов; остальным присвоить rejected/не добавлять в активную библиотеку.
8. Сгенерировать каталог и записать краткий отчёт с открытыми вопросами.

## Критерии завершения

Направление считается исследованным, когда:
- охвачены важные категории и основные альтернативы;
- у кандидатов есть проверенные первоисточники;
- метрики и лицензии датированы;
- бесплатные и платные модели разделены;
- совместимость проверена для конкретной среды;
- выводы имеют ограничения и сравнительную аргументацию;
- каталог проходит локальную и CI-проверку.

## Уже подтверждено в текущей сессии

- Desktop Commander: компьютер был Online; проверены чтение каталога, создание папок, запись файлов и PowerShell-команды.
- GitHub: приватный репозиторий создан и первый commit отправлен.
- GitHub Actions: workflow обновления каталога создан; execution state отслеживается отдельно.
- TinyFish browser automation: использован для создания приватного репозитория.

Эти наблюдения не заменяют полный технический и security-аудит каждого продукта.
