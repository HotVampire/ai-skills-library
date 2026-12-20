# GitHub: инженерия репозитория и collaboration workflows

**Проверено:** 20.12.2026\
**Источники:** GitHub Docs, GitHub CLI manual, GitHub REST/GraphQL references.

## 1. GitHub Repository — не только remote Git

GitHub добавляет над Git объекты сотрудничества и governance:
- Issues — проблема/задача, обсуждение, labels, assignees и milestones.
- Pull Requests — изменение с base/head branches, diff, checks, conversation и review.
- Discussions — тематические обсуждения сообщества/пользователей.
- Projects — планирование и представления Issue/PR в виде таблиц, boards и roadmaps.
- Releases — версионированная публикация notes и assets, обычно привязанная к Git tag.
- Environments — deployment-specific variables/secrets и approval gates.
- CODEOWNERS — автоматическое назначение владельцев на review по путям.
- Rulesets/branch protection — ограничения над updates, deletion, required status checks/reviews и signed commits.

## 2. Рекомендуемый Issue → PR процесс

1. Создай Issue с problem statement, expected behavior, acceptance criteria, scope и evidence.
2. Назначь label/milestone/owner, если это помогает управлять потоком.
3. Создай feature branch от согласованной базы.
4. Делай маленькие логические commits и держи branch актуальной.
5. Открой PR с контекстом, связанным Issue, описанием изменений и test evidence.
6. Проведи review: correctness, design, security, tests, docs и scope.
7. Required checks должны завершиться успешно; автор/ревьюер не должен обходить политику review.
8. Merge выполняет уполномоченный пользователь по выбранной стратегии.
9. Release/tag/package публикация — отдельная операция с собственным одобрением и проверкой.

PR template и issue templates полезны, когда задают реально используемые вопросы, а не формальный бюрократический текст.

## 3. Branch protection и rulesets

Rulesets задают правила для branch/tag и могут применяться на уровнях repository/organization/enterprise. Проверяй effective rules для целевой branch, поскольку ограничения могут наследоваться с более высокого уровня. Набор функций и доступность зависят от плана GitHub и типа аккаунта.

Практические меры для main:
- запрет force push/deletion;
- required status checks;
- pull request review и число approvals, соразмерное команде;
- dismiss stale approvals при новых commits, если нужен повторный review;
- require signed commits, если project policy предусматривает;
- CODEOWNERS для critical modules;
- линейная история — только если соответствует выбранной merge strategy.

Для одиночного частного проекта лучше иметь небольшой понятный набор правил, а не включать всё подряд.

## 4. Permissions и аутентификация

GitHub App обычно предпочтительнее OAuth app для автоматизаций, которым нужны repository-specific permissions и короткоживущие installation access tokens. Fine-grained PAT — альтернатива для пользователя, когда App flow недоступен. Classic PAT с широким repo scope используй только если endpoint не поддерживает более узкий вариант.

Разделяй:
- доступ пользователя к GitHub UI;
- scopes подключённого ChatGPT connector;
- локальную авторизацию GitHub CLI;
- токен отдельного runtime;
- permissions конкретного GitHub Actions job.

Это разные trust boundaries. Наличие GitHub connector не даёт локальному Python runtime автоматически использовать его credential store.

## 5. GitHub CLI и API

GitHub CLI (gh) — command-line interface для работы с GitHub из terminal и scripts. Сначала проверяй gh --version и gh auth status, затем используй нужные команды (gh repo, gh issue, gh pr, gh release, gh workflow, gh api). Не выводи token и не передавай секреты аргументами.

REST API удобно для прямых endpoint operations; GraphQL — для связанных данных и выборки полей. При API работе:
- pin API version/header, когда требуется;
- используй pagination (REST page/per_page, GraphQL cursor);
- уважай rate limits и вторичные ограничения;
- используй conditional requests/ETag;
- обрабатывай 401/403/404/409/422/429 и transient errors;
- перепроверяй результат read-only запросом.

Webhooks должны подтверждать signature и дедуплицировать delivery IDs; не принимай любой incoming JSON как доверенную команду.

## 6. GitHub Actions, security features

GitHub Actions — CI/CD runner, способный выполнять произвольный код с доступом к repository token, secrets и artifacts. Для каждого workflow задавай минимальные permissions. Третьи Actions pin на полный commit SHA или dependency lockfile. Опасны привилегированные pull_request_target/workflow_run при запуске непроверенного fork code, небезопасные cache keys, shell interpolation из event data и избыточные write tokens.

GitHub security features включают dependency graph и Dependabot alerts; code scanning, secret scanning, push protection и dependency review имеют ограничения по repository visibility и планам. Для private repo проверяй текущую entitlement/setting; не предполагай, что функция включена.

## 7. Планирование и governance

Milestones помогают сгруппировать issues по версии/цели. Labels должны иметь понятную таксономию: type, priority, status, area. GitHub Projects полезны для backlog/roadmap, но не обязательны, если solo workflow проще в Issues + milestones.

Discussions используют для вопросов/предложений, не заменяя tracked issues для обязательных действий.

## 8. Источники

- GitHub Docs: https://docs.github.com/
- Issues: https://docs.github.com/en/issues
- Pull Requests: https://docs.github.com/en/pull-requests
- Rulesets: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets
- CODEOWNERS: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners
- GitHub CLI: https://cli.github.com/manual/
- REST API: https://docs.github.com/en/rest
- GraphQL API: https://docs.github.com/en/graphql
- GraphQL pagination: https://docs.github.com/en/graphql/guides/using-pagination-in-the-graphql-api
- Rate limits: https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api
- GitHub Apps vs OAuth apps: https://docs.github.com/en/apps/oauth-apps/building-oauth-apps/differences-between-github-apps-and-oauth-apps
- Secure use of Actions: https://docs.github.com/en/actions/reference/security/secure-use
- GitHub security features: https://docs.github.com/en/code-security/getting-started/github-security-features
