# Продвинутые практики Git и восстановление истории

**Проверено:** 20.12.2026\
**Тип:** технический конспект по Git Reference и Pro Git.

## 1. Merge, rebase и история

**Merge** сохраняет исходные commit IDs и соединяет две истории. Используй для интеграции общих ветвей и там, где важно сохранить фактическую последовательность совместной работы.

**Rebase** заново применяет commits на другую базу и создаёт новые commit IDs. Подходит для личной feature branch до публикации; не переписывай историю, уже используемую другими участниками, без координации.

**Squash merge** объединяет серию commits в один итоговый commit; полезно для чистой main history, но теряет отдельные commit границы в основной ветке. Выбор определяется политикой проекта.

**Cherry-pick** переносит commit (или диапазон) выборочно. Сохраняй traceability исходного SHA; не используй cherry-pick вместо общего merge, если ветви уже должны быть интегрированы.

## 2. Конфликты

1. Прочитай сообщения Git и определи конфликтующие paths.
2. Для каждого файла проверь base/ours/theirs и связанные изменения.
3. Не выбирай одну сторону целиком без сравнения semantics.
4. Удали conflict markers и проверь, что результат синтаксически валиден.
5. Запусти тесты, связанные с изменённой областью.
6. Проверь git diff --check и полный итоговый diff.

При сложном конфликте можно использовать merge-base и git show :1:path, :2:path, :3:path, чтобы увидеть base/ours/theirs в index stages.

## 3. Reflog и восстановление

Reflog фиксирует обновления локальных refs (включая HEAD) и часто помогает найти потерянный branch tip. Он локален, имеет срок хранения и не заменяет backup.

Порядок диагностики:
1. прекрати дальнейшие операции, способные переписать refs/объекты;
2. сохрани текущий status и копию критичных файлов;
3. изучи git reflog --all --date=iso;
4. изучи git log --all --reflog --oneline --decorate;
5. при необходимости используй git fsck --full для найденных dangling/unreachable objects;
6. осмотри candidate SHA командой git show;
7. до переустановки refs согласуй восстановление и назови recovery branch;
8. повторно проверь историю, status и целевые файлы.

Не запускай git gc, git prune и массовый cleanup до поиска нужных объектов. Не обещай восстановление объектов, которые уже удалены и не имеют backup/ref.

## 4. Bisect и blame

- git bisect выполняет бинарный поиск проблемного commit между known-good и known-bad.
- Заранее подготовь воспроизводимый test script; проверка должна быть детерминированной и не изменять внешнее состояние.
- Заверши bisect командой git bisect reset, чтобы вернуться в исходное состояние.
- git blame показывает, какой commit последним менял строки, но не отвечает автоматически на вопрос «почему». Читай commit и PR/Issue context.

## 5. Worktrees, sparse checkout и partial clone

**git worktree** создаёт дополнительное рабочее дерево, связанное с общей repository metadata. Это позволяет параллельно работать с несколькими ветвями без постоянного switch. Refs в основном общие, HEAD — per-worktree. Учитывай, что одна branch не должна быть checkout одновременно в нескольких worktrees обычным способом.

**Sparse checkout** ограничивает рабочее дерево нужными каталогами; объекты и index могут содержать больше данных, чем видимо в checkout.

**Partial clone** позволяет получать неполную object database и загружать недостающие объекты по мере доступа (например, blobless). Не путай его со shallow clone: shallow ограничивает историю по глубине, partial clone — тип/объём объектов.

Эти инструменты полезны в больших monorepo, но усложняют среду; для небольшой библиотеки или solo-проекта часто избыточны.

## 6. Submodules и Git LFS

Submodule фиксирует конкретный commit вложенного репозитория. Это не обычная папка с автоматически обновляемым содержимым: нужно управлять .gitmodules, URL, commit pointer и командой update. Не обновляй submodule до latest без изменения pointer и review.

Git LFS заменяет большие бинарники pointer-файлами и отдельным storage. Проверяй LFS availability в CI, transfer quotas, backups и filter installation. LFS не является substitute для Git history hygiene.

## 7. Hooks, signing и attributes

Hooks можно использовать для локальных quality gates, но они исполняют код. Не включай непроверенные hooks из чужого репозитория. Signed commits/tags подтверждают криптографическое происхождение при корректной валидации ключа; они не доказывают отсутствие багов.

Attributes могут менять line endings, merge behavior, diff driver и фильтры. Любой clean/smudge filter требует review, так как исполняется при чтении/записи файлов.

## 8. Performance и обслуживание

Для крупных репозиториев Git использует packfiles, delta compression, commit-graph и maintenance tasks. git gc/prune могут удалять unreachable objects после срока хранения, поэтому не запускай их как «исправление» без backup и понимания reflog retention. Оптимизируй после измерения размера history, object count и частоты checkout, а не ради профилактического усложнения.

## 9. Источники

- Git Reference: https://git-scm.com/docs
- Pro Git, Git Branching: https://git-scm.com/book/en/v2/Git-Branching
- Pro Git, Git Internals: https://git-scm.com/book/en/v2/Git-Internals
- Git reflog: https://git-scm.com/docs/git-reflog
- Git fsck: https://git-scm.com/docs/git-fsck
- Git bisect: https://git-scm.com/docs/git-bisect
- Git worktree: https://git-scm.com/docs/git-worktree
- Sparse checkout: https://git-scm.com/docs/git-sparse-checkout
- Partial clone: https://git-scm.com/docs/partial-clone
- Git submodule: https://git-scm.com/docs/git-submodule
- Git LFS: https://git-lfs.com/
