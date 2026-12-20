---
name: "mcp-server-security-review"
description: "Assesses an MCP server before connection by inspecting its publisher, code, package, transport, tools, prompts, resources, permissions, secrets, network access and supply-chain risks. Use before installing or authorizing any new MCP server."
license: Internal
compatibility: Portable Agent Skills file; host must provide the relevant tools and permissions.
metadata:
  id: "mcp-server-security-review"
  kind: "skill"
  category: "quality"
  subcategory: "security"
  display_name: "Аудит безопасности MCP-серверов"
  summary: "Проверяет MCP-сервер до подключения: код, издателя, transport, инструменты, разрешения, секреты, сетевые обращения и supply chain."
  source_type: "internal"
  source_url: ""
  upstream_repository: ""
  status: "draft"
  tier: "unassessed"
  rating: ""
  rating_rationale: "Внутренняя методика; требуется проверка на реальных задачах."
  priority: "high"
  pricing: "free"
  last_checked: "2026-12-18"
  last_activity: ""
  github_stars: ""
  github_forks: ""
  compatibility_matrix: "{\"agent_skills\":\"supported\",\"chatgpt_native\":\"manual-loading\",\"chatgpt_connector\":\"unknown\",\"mcp_client\":\"optional\",\"external_runtime\":\"not-required\",\"local_gui_cli\":\"optional\"}"
  security_review_status: "partial"
  security_risk_level: "high"
  tags: "[\"mcp\",\"security\",\"permissions\",\"prompt-injection\",\"supply-chain\",\"least-privilege\"]"
  evidence: "[{\"title\":\"MCP reference servers repository\",\"url\":\"https://github.com/modelcontextprotocol/servers\",\"checked_on\":\"2026-12-18\",\"notes\":\"Repository warns that reference servers are educational and not production-ready; some old servers are archived.\"},{\"title\":\"MCP Registry\",\"url\":\"https://registry.modelcontextprotocol.io/\",\"checked_on\":\"2026-12-18\",\"notes\":\"Official directory for published MCP servers; registry presence is discovery evidence, not a security certification.\"},{\"title\":\"Microsoft Playwright MCP\",\"url\":\"https://github.com/microsoft/playwright-mcp\",\"checked_on\":\"2026-12-18\",\"notes\":\"Example of an actively maintained specialized MCP server; still requires client and permission review.\"}]"
---

# Аудит безопасности MCP-серверов

## Назначение
Проверять MCP-сервер до подключения и не допускать выдачу избыточных прав стороннему коду.

## Когда использовать
Перед установкой, запуском, подключением или расширением прав MCP-сервера; при обновлении major version, замене пакета или смене владельца.

## Когда не использовать
Не проводи полный source-code audit для уже используемого официального connector, если запрос касается только чтения его документации. Зафиксируй ограниченный объём проверки.

## Входные данные
Репозиторий/registry listing, пакет и версия, transport, manifest/config, требуемые tools/resources/prompts, client, scopes и типы доступных данных.

## Процесс
1. Подтвердить canonical publisher, organization и официальный домен.
2. Проверить license, releases, pushed_at, vulnerabilities, issues и security policy.
3. Проверить соответствие registry metadata реальному package/repository и версии.
4. Изучить исполняемый entry point, dependencies, install scripts, Docker image и lifecycle scripts.
5. Просмотреть полный список tools, resources, prompts и аргументы, включая side effects.
6. Определить transport: stdio или Streamable HTTP; для remote server проверить endpoint, TLS, authentication и host.
7. Построить data-flow: какие локальные файлы, API, базы, переменные и credentials доступны.
8. Оценить prompt injection, shell/SQL execution, path traversal, SSRF, arbitrary file access, exfiltration и log leakage.
9. Ограничить разрешения по least privilege: конкретные каталоги, readonly where possible, scoped credentials, allowlist tools.
10. Запустить в sandbox без секретов; проверить отрицательные кейсы и сетевые обращения.
11. Описать остаточный риск, rollback, version pinning и approval gate.
12. Только после проверки рекомендовать подключение; установка/подключение остаются отдельным действием пользователя.

## Используемые инструменты
GitHub source/commit inspection, package registry, SBOM/dependency tools, container inspection, MCP Inspector и sandbox. Инструменты не устанавливать без разрешения владельца окружения.

## Результат
Риск-матрица, список разрешённых tools, scopes и data sources, тесты, limitations, version pinning и рекомендация: allow / allow with limits / sandbox only / reject.

## Контроль качества
Registry listing — источник для discovery, не знак безопасности. Reference server не считать production-ready без отдельной проверки. Unknown license и missing publisher evidence — блокирующие вопросы для копирования/production.

## Ограничения и безопасность
Не запускать неизвестный сервер с полным filesystem, shell или database access. Не вставлять токены в конфиг репозитория. Не передавать приватные документы внешнему server без явного согласия.

## Примеры
- Проверить MCP с filesystem tool: ограничить корень одной рабочей папкой и проверить попытки выхода за путь.
- Проверить browser MCP: отдельно оценить доступ к cookies, локальным хостам и отправке форм.
- Отклонить старый archived server, если существует активная официальная альтернатива.

## Источники
https://github.com/modelcontextprotocol/servers
https://registry.modelcontextprotocol.io/
https://github.com/microsoft/playwright-mcp
