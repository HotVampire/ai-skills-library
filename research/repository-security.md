# Безопасность Git-репозиториев и software supply chain

**Проверено:** 20.12.2026\
**Основа:** GitHub security documentation, OpenSSF Scorecard и официальные scanner docs.

## 1. Модель угроз

| Актив | Угроза | Последствие | Основные меры |
|---|---|---|---|
| Git working tree/history | публикация token/password/key | account compromise, data leak | ignore + secret scan + history review + rotation |
| GitHub Actions | malicious third-party action/tag | arbitrary code, credential exfiltration | SHA pinning, source review, least privilege |
| PR/fork input | untrusted code/event data | code execution, shell injection | safe triggers, env indirection, isolation |
| Dependencies | compromised package/maintainer | supply-chain compromise | lockfiles, provenance, vulnerability scan |
| Repository access | overprivileged PAT/App | repository/data mutation | fine-grained permissions, scoped install |
| Release pipeline | artifact substitution | malicious release | signing/provenance, artifact verification |
| Local tools | malicious hooks/scripts/MCP | local file/system compromise | inspect, sandbox, scoped paths |

## 2. Secrets

1. Секрет не должен попадать в source, .env, notebook output, logs, issues, PR, artifacts или remote URL.
2. .gitignore предотвращает случайный tracking новых файлов; он не очищает Git history и не удаляет secret из уже tracked file.
3. Проверяй working tree, staged index и commit history. Различай regex-pattern scan, специализированный scanner и GitHub secret scanning.
4. При подтверждённой утечке считай credential compromised: нужна безопасная ротация и анализ доступа. Удаление строки из последнего файла не аннулирует secret.
5. Не печатай значение secret в отчёт; сообщай тип, путь, commit и безопасную процедуру реакции.

## 3. GitHub Actions

- Workflow/job permissions должны быть минимальными; contents: read — безопасная базовая точка для большинства checks.
- Для third-party actions предпочитай full-length commit SHA. Short tag вроде v1/v7 может переместиться.
- Проверяй SHA в upstream repository и verified release; не доверяй fork SHA.
- Не запускай непроверенный PR code через pull_request_target с доступом к secrets или base token.
- Осторожно работай с workflow_run, cache keys, artifacts и checkout credentials.
- PR title/body/branch names и issue text — untrusted input. Не подставляй их непосредственно в shell script; передавай через env и quoting.
- Разделяй read-only checks и deploy jobs, давая write permissions только нужному job.
- Используй protected environments/approvals для production, если это доступно.
- Не создавай workflow, автоматически выполняющий push/release/deploy, без ясной политики владельца.

## 4. Dependencies и supply chain

- Используй lockfiles и проверенные registries; анализируй transitive dependencies.
- Обновляй зависимости небольшими группами с release notes и тестами.
- Проверяй license и provenance конкретного package, а не только GitHub root repository.
- Выбирай vulnerability scanner под понятный scope: manifest, filesystem, container, IaC или remote repository.
- SBOM (SPDX/CycloneDX) перечисляет компоненты, но не доказывает их безопасность.
- Artifact signing/attestations и SLSA provenance усиливают доказуемость происхождения, но требуют корректной verification policy.

## 5. Repository-level controls

- Branch rules: protect main, block force push/deletion, require checks/review соразмерно риску.
- CODEOWNERS полезен, когда owners реально реагируют на review requests.
- Fine-grained PAT/GitHub Apps: минимум repositories и permissions.
- Dependabot alerts зависят от поддерживаемого dependency graph; Code scanning, Secret Protection, push protection и dependency review зависят от visibility и GitHub plan.
- Для private repos не предполагай наличие security features без проверки entitlement/settings.

## 6. Инструменты и ограничения

- Gitleaks: secret patterns в Git/files; возможны false positives и новые нестандартные credential patterns.
- Trivy repo: vulnerability, misconfiguration, secret и license scans по source/lockfiles; не покрывает все runtime behaviors.
- Semgrep: static pattern/rule analysis; результат зависит от ruleset, языка и конфигурации.
- OpenSSF Scorecard: heuristic posture signals, не source audit и не certification.
- Dependabot/Renovate: dependency update automation, не замена review и тестам.
- zizmor: static audit GitHub Actions, не всей CI инфраструктуры.

## 7. Минимальный план для частного solo-репозитория

1. Keep secrets out of Git; .env.example содержит только placeholders.
2. contents: read в CI и full SHA pins для Actions.
3. No automatic commit/push workflow unless owner explicitly wants it.
4. Local read-only audits before PR/publish.
5. Dependabot alerts/dependency graph, если включены текущим планом.
6. Optional Gitleaks or Trivy после оценки cost, false positives и private repo policy.
7. Review branch rules и account scopes до включения write operations.

## 8. Источники
- GitHub secure use: https://docs.github.com/en/actions/reference/security/secure-use
- GitHub repository security settings: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-security-and-analysis-settings-for-your-repository
- GitHub Advanced Security: https://docs.github.com/en/get-started/learning-about-github/about-github-advanced-security
- Dependabot alerts: https://docs.github.com/en/code-security/concepts/supply-chain-security/dependabot-alerts
- OpenSSF Scorecard: https://scorecard.dev/
- Trivy repository scan: https://trivy.dev/docs/latest/guide/target/repository/
- Gitleaks: https://github.com/gitleaks/gitleaks
- Semgrep: https://semgrep.dev/docs/
- SLSA: https://slsa.dev/
- SPDX: https://spdx.dev/
