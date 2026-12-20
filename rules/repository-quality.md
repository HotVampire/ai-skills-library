# Стандарт качества репозитория

## Основные области
1. Структура: понятное разделение исходников, тестов, конфигурации, docs, assets и generated outputs.
2. Архитектура: явные границы, направленные зависимости, минимальная связность, documented decisions.
3. Код: читаемость, типизация по стеку, обработка ошибок, отсутствие секретов и неиспользуемого кода.
4. Тесты: воспроизводимые unit/integration/E2E сценарии согласно риску и масштабу проекта.
5. Зависимости: manifests и lockfiles согласованы; версии и лицензии понятны.
6. CI: проверки повторяемы локально и в CI; workflow имеет минимальные permissions.
7. Документация: install/run/test, конфигурация, ограничения, примеры и recovery instructions актуальны.
8. DX: понятный старт, единые команды, быстрые проверки и полезные сообщения об ошибках.
9. Release: версия, changelog, provenance и rollback подготовлены соразмерно продукту.

## Выбор инструментов
- Python: Ruff (lint/format), pytest или unittest (tests), mypy/basedpyright (typing) — выбирать по существующему стеку.
- Workflow: actionlint (syntax/semantics), zizmor (security analysis).
- Secrets: Gitleaks.
- Vulnerabilities/SBOM/misconfiguration: Trivy.
- Multi-language static analysis: Semgrep или CodeQL, исходя из доступности/лицензий/плана.
- Supply chain posture: OpenSSF Scorecard.
- Hooks: pre-commit — только когда локальная hook policy приносит пользу и команда согласна с bootstrap.
- Dependency automation: Dependabot или Renovate — выбрать один основной workflow, избегать дублирующих PR.
- Не включать MegaLinter/Super-Linter поверх набора уже работающих инструментов без измеримой пользы.

## Оценка
- Critical: возможна потеря данных, секретов, контроль над production или обход критических прав.
- High: нарушена основная функция/безопасность/воспроизводимость.
- Medium: заметное снижение поддержки, test coverage или UX.
- Low: локальный дефект/небольшой debt.
- Informational: наблюдение/предложение без доказанного дефекта.

Каждая finding должна иметь файл/ссылку, evidence, impact, способ воспроизведения, recommendation и validation. Не использовать один общий score вместо этих данных.

## Quality gate
Acceptance criteria -> tests -> static checks -> security -> docs -> diff review -> final Git status. Непроведённая проверка должна иметь статус not_run.
