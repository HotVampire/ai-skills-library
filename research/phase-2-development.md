# Phase 2 — программирование и разработка

**Дата:** 18.12.2026\
**Статус:** начальное покрытие; не является исчерпывающим аудитом всех языков и фреймворков.

## 1. Результат

Созданы внутренние Skills:
- python-development;
- web-development;
- api-integration;
- software-project-workflow;
- release-management;
- qa-test-planning;
- desktop-commander-safe-operations.

Их назначение — задавать воспроизводимый процесс разработки, проверки и релиза, а не утверждать, что все языки/среды поддерживаются текущим ChatGPT.

## 2. Приоритетные внешние источники

| Проект | Назначение | Проверенные данные на 18.12.2026 | Первичное решение |
|---|---|---|---|
| openai/openai-agents-python | Python runtime для agents, handoffs, guardrails и tracing | 31 361 stars; 5 266 forks; MIT; pushed 2026-12-18 17:02 UTC | Candidate для внешнего Python orchestrator |
| microsoft/skills | Azure SDK и AI skills/agents | 3 353 stars; 393 forks; MIT; pushed 2026-12-18 11:03 UTC | Candidate для Azure-specific workflows |
| vercel-labs/skills | CLI для поиска/установки/sync Skills | 44 169 stars; 3 982 forks; MIT; pushed 2026-12-17 05:11 UTC | Инструмент управления, не Skill; требует Node.js >=22.20 |
| microsoft/playwright-mcp | Browser automation via MCP | 41 214 stars; 3 636 forks; Apache-2.0; pushed 2026-12-17 23:28 UTC | Candidate, requires Node.js >=20 and MCP client |
| modelcontextprotocol/python-sdk | Python SDK for MCP client/server | 25 197 stars; 4 272 forks; MIT; pushed 2026-12-18 16:57 UTC | Candidate для своих MCP-интеграций |

Метрики — снимок GitHub API; не использовать как рейтинг качества.

## 3. Архитектурные принципы для разработки

- Сначала изучать existing repo, локальные инструкции и Git status.
- Сохранять минимальный diff и не добавлять зависимости без причины.
- Использовать typing/contracts и явную обработку ошибок.
- Тестировать failure cases, retries, rate limits и идемпотентность.
- Секреты хранить вне Git и логов.
- Отделять локальные изменения, commit и push; внешняя публикация требует разрешения.
- Для внешних API брать документацию и контракт из официального источника.

## 4. Покрытие и пробелы

### Покрыто внутренними инструкциями
Python core, API integration, web application workflow, Git/репозиторий, тест-планирование, локальная автоматизация и release gates.

### Требует отдельного исследования
- Django, Flask, FastAPI deep patterns;
- Pandas/NumPy/SciPy/SymPy и data processing;
- React/Next.js, Vue, Node.js deep patterns;
- PostgreSQL/Redis/database migrations;
- C/C++, C#, Java, PHP, Go, Rust;
- VK/Telegram/Discord SDK specifics and Russian payment provider integrations;
- PWA, native mobile, Unity/Godot/Unreal;
- Docker/Kubernetes/Nginx/Linux/Windows security hardening.

## 5. Источники

https://docs.python.org/3/\
https://docs.pytest.org/en/stable/\
https://fastapi.tiangolo.com/\
https://developer.mozilla.org/en-US/docs/Web\
https://web.dev/learn/\
https://owasp.org/www-project-top-ten/\
https://spec.openapis.org/oas/latest.html\
https://owasp.org/API-Security/\
https://github.com/openai/openai-agents-python\
https://github.com/microsoft/skills\
https://github.com/vercel-labs/skills\
https://github.com/microsoft/playwright-mcp\
https://github.com/modelcontextprotocol/python-sdk
