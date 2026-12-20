# Политика версий, релизов и публикации

## До релиза
1. Определи тип поставляемого артефакта и потребителей.
2. Выбери versioning scheme. Используй Semantic Versioning только если проект имеет совместимый публичный API/контракт; для приложений/учебных репозиториев уместна простая версия или дата.
3. Подготовь changelog с user-visible changes, breaking changes, migrations, security notes и known limitations.
4. Проверь tests, quality gates, dependency updates, licenses, security findings и документацию.
5. Убедись, что версия, tag, package metadata и release notes согласованы.
6. Проверь build reproducibility и состав артефакта; включай SBOM/provenance, если это соответствует риску.
7. Подготовь backup/rollback, schema migration plan и health checks для deployable services.

## Публикация
- Commit, tag, push, merge, publish package, create release и deploy — разные действия; разрешение на одно не означает разрешение на остальные.
- Проверяй target repository, branch, tag и release channel перед действием.
- Подписывай commits/tags, если проект/организация требует этого и signing key доступен безопасно.
- Не отключай branch protection или required checks для ускорения релиза.
- Для deployment используй защищённые environments/approvals и минимальные credentials.
- После публикации проверь фактический tag, artifact, checks, release notes и health status.

## После релиза
Сохрани release evidence, известные ограничения, rollback status и план обновлений. Не объявляй успешный deploy по одному лишь успешному build.
