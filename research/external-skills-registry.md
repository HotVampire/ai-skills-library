# Реестр внешних Agent Skills, коллекций и менеджеров

**Дата среза GitHub API:** 18.12.2026 UTC\
**Правило:** stars/forks и pushed_at относятся к моменту запроса API 18.12.2026; они быстро меняются. Popularity не равна quality. Внешние материалы в библиотеку не копировались.

## 1. Кандидаты Agent Skills и curated collections

| Решение | Категория | Stars | Forks | Последний push (UTC) | Лицензия | Совместимость и ограничения | Статус / решение |
|---|---|---:|---:|---|---|---|---|
| [anthropics/skills](https://github.com/anthropics/skills) | Официальная коллекция Skills Anthropic | 209 375 | 24 511 | 2026-12-17 21:38 | Не удалось установить общий SPDX; LICENSE не найден | README определяет коллекцию как реализацию Skills для Claude. Лицензия каждого материала требует проверки; автоматическое копирование запрещено | Candidate / читать и изучать структуру, не копировать |
| [github/awesome-copilot](https://github.com/github/awesome-copilot) | Community agents, instructions, skills, hooks, plugins | 42 252 | 5 608 | 2026-12-18 03:41 | MIT для репозитория | Целевой UX — GitHub Copilot; README предупреждает проверять сторонние agent/skill материалы перед установкой | Candidate / сильный источник обнаружения, проверять каждую запись отдельно |
| [microsoft/skills](https://github.com/microsoft/skills) | Skills, custom agents, AGENTS.md и MCP конфигурации для Azure/AI | 3 353 | 393 | 2026-12-18 11:03 | MIT | Активная WIP-коллекция; README сообщает о 175 Skills. Есть тестовая инфраструктура и установка через skills CLI | Candidate / высокий интерес к Azure, SDK, Microsoft AI |
| [MicrosoftDocs/Agent-Skills](https://github.com/MicrosoftDocs/Agent-Skills) | Skills по Microsoft Learn и Azure | 843 | 135 | 2026-12-15 06:25 | CC-BY-4.0 | Требует атрибуции и соблюдения условий CC-BY-4.0; тесно связана с документацией Microsoft | Candidate / использовать как указатель на документацию, адаптации только с атрибуцией |
| [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | Официальная коллекция Vercel | 36 085 | 3 166 | 2026-12-11 12:34 | API не вернул лицензию; отдельный LICENSE не обнаружен | README подтверждает формат Agent Skills; особенно полезна web/React/Next/Vercel оптимизация. Общая лицензия не подтверждена | Candidate / изучать отдельные навыки и проверять лицензию до копирования |
| [Owl-Listener/designer-skills](https://github.com/Owl-Listener/designer-skills) | Дизайн, UX research, design systems, UI, interaction, visual critique | 3 745 | 478 | 2026-11-30 23:30 | MIT | README описывает набор Skills, commands и plugins для Claude Code/Gemini CLI; общий перенос в другие клиенты не гарантирован | Candidate / приоритетный источник по дизайн-процессам; не устанавливать без проверки |
| [AlpaZZ/office-agent-skills](https://github.com/AlpaZZ/office-agent-skills) | Word, PowerPoint, Excel и проверка ссылок | 1 | 0 | 2026-10-07 22:42 | MIT | README заявляет DOCX/PPTX/XLSX, LaTeX equations, Zotero и CrossRef/arXiv проверки. Малое сообщество; зависимости и скрипты требуют ручного аудита | Candidate / узкий полезный кандидат, только sandbox review |
| [openai/skills](https://github.com/openai/skills) | Старый каталог Codex Skills | 30 465 | 2 180 | 2026-10-28 17:31 | API не вернул SPDX; LICENSE не обнаружен | README прямо помечает репозиторий как deprecated и направляет к openai/plugins и актуальной документации Codex | Rejected as current upstream / не использовать как актуальную основу |
| [openai/plugins](https://github.com/openai/plugins) | Текущие Codex plugin examples | 11 925 | 1 399 | 2026-12-18 00:03 | Общая лицензия репозитория не установлена; в manifest openai-developers указана Proprietary | Plugin содержит manifest plugin.json, может включать skills/, .mcp.json, .app.json, agents/, hooks и assets. Проверять license каждого plugin | Candidate / важен как пример упаковки, не копировать Proprietary plugin |
| [vercel-labs/skills](https://github.com/vercel-labs/skills) | CLI для поиска/установки/sync Agent Skills | 44 169 | 3 982 | 2026-12-17 05:11 | MIT | CLI поддерживает множество coding agents; README требует Node.js >=22.20. Команды add/find/use/sync/install/list/check/update/remove/init/config | Tool candidate / не Skill; не установлен, runtime пользователя не проверен |

## 2. Решения и приоритеты

### Высокая ценность для дальнейшего исследования
- github/awesome-copilot — разнообразные инструкции, Skills, agents, hooks и plugins; полезен как каталог кандидатов.
- microsoft/skills — примеры инженерных Skills, SDK, Azure и AI Foundry с тестами.
- Owl-Listener/designer-skills — специализированная коллекция UX/UI, design systems и critique; сопоставить с собственными задачами.
- openai/plugins — текущий Codex packaging pattern с явным plugin manifest и отдельными skill/app/MCP surfaces.
- vercel-labs/agent-skills — специализированные web skills; требуется проверка лицензии и клиентских ограничений.

### Требуют осторожности
- anthropics/skills — нет установленной общей лицензии. Нельзя считать публичную доступность разрешением на копирование.
- MicrosoftDocs/Agent-Skills — CC-BY-4.0 требует атрибуции и корректного указания изменений.
- AlpaZZ/office-agent-skills — полезное тематическое совпадение, но очень низкий adoption signal; необходимы code/dependency tests.
- openai/skills — deprecated по собственному README.
- openai/plugins — plugin license может быть Proprietary даже при публичном GitHub; проверять конкретный manifest.

## 3. Определения статусов

- Candidate — найдено и первично проверено по README/API/license, практическая проверка не завершена.
- Reviewing — проводится более глубокая оценка содержимого/кода.
- Adapted — создана самостоятельная внутренняя процедура на основе разрешённых источников и собственного процесса.
- Verified — конкретный сценарий протестирован; обязательно указать scope и дату.
- Rejected/deprecated — не использовать как рекомендуемую основу.

## 4. Что не делалось

- Ни один внешний репозиторий не клонировался.
- Внешние SKILL.md или скрипты не копировались.
- Никакие CLI и плагины не устанавливались.
- Совместимость не объявляется подтверждённой только из-за поддержки Agent Skills формата.
- Звёзды не используются как оценка качества.

## 5. Первичные источники

- https://agentskills.io/specification
- https://github.com/anthropics/skills
- https://github.com/github/awesome-copilot
- https://github.com/microsoft/skills
- https://github.com/MicrosoftDocs/Agent-Skills
- https://github.com/vercel-labs/agent-skills
- https://github.com/Owl-Listener/designer-skills
- https://github.com/AlpaZZ/office-agent-skills
- https://github.com/openai/skills
- https://github.com/openai/plugins
- https://github.com/vercel-labs/skills

## 1.1. Стоимость, оценка и приоритет следующей проверки

Числовая оценка качества намеренно не присваивается: для неё ещё не выполнены практические tests. Приоритет ниже означает приоритет дальнейшего исследования, а не quality tier.

| Решение | Стоимость доступа к исходнику | Потенциальная стоимость использования | Оценка качества | Приоритет дальнейшей проверки |
|---|---|---|---|---|
| anthropics/skills | Публичный репозиторий доступен бесплатно | Claude/runtime/API может быть платным; зависит от продукта/тарифа | Не оценена | A |
| github/awesome-copilot | Публичный репозиторий MIT | Copilot CLI/IDE/модельные функции могут требовать подписку/платный тариф | Не оценена | A |
| microsoft/skills | Публичный репозиторий MIT | Azure/AI Foundry/модели могут тарифицироваться отдельно | Не оценена | A |
| MicrosoftDocs/Agent-Skills | Публичные docs CC-BY-4.0 | Документы доступны бесплатно; используемые cloud services могут тарифицироваться отдельно | Не оценена | B |
| vercel-labs/agent-skills | Публичный репозиторий; общая лицензия требует уточнения | Модель/API и Vercel hosting могут иметь отдельную стоимость | Не оценена | A |
| Owl-Listener/designer-skills | Публичный репозиторий MIT | Claude Code/Gemini CLI/runtime может требовать подписку или платный API | Не оценена | A |
| AlpaZZ/office-agent-skills | Публичный репозиторий MIT | Базовый код может быть free; отдельные внешние сервисы/инструменты могут иметь тарифы | Не оценена | B |
| openai/skills | Публичный, но deprecated | Актуальное использование не рекомендуется | Не оценена | D |
| openai/plugins | Публичные примеры; license зависит от plugin | Модели/API и подключённые продукты могут тарифицироваться; пример OpenAI Developers Proprietary | Не оценена | B |
| vercel-labs/skills | CLI MIT, доступ к исходнику free | Node.js бесплатен; использование внешних моделей/агентов может тарифицироваться | Не оценена | A |

### Как читать стоимость

Публичная доступность исходника, свободная лицензия, бесплатный runtime, бесплатный inference и бесплатный cloud hosting — разные вещи. Ни один кандидат нельзя называть «полностью бесплатным» без проверки всей цепочки эксплуатации.
