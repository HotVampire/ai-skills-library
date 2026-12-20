# Git: модель данных, команды и рабочий процесс

**Проверено:** 20.12.2026\
**Основные источники:** официальная документация Git и Pro Git.\
**Цель:** сформировать переносимые правила безопасной работы с Git на Windows, Linux и macOS.

## 1. Git как база объектов и граф истории

Git хранит содержимое как неизменяемые объекты:
- **blob** — содержимое файла без имени и пути;
- **tree** — дерево каталогов: имена, режимы и ссылки на blobs/trees;
- **commit** — snapshot tree, родители, автор/committer, время и сообщение;
- **tag object** — аннотированный тег, который может содержать сообщение и подпись.

Commit образуют направленный ациклический граф. Ветка — изменяемая ссылка на commit; annotated tag — отдельный tag object; lightweight tag — ссылка без отдельного объекта. Имена refs не следует править прямой записью в .git: пользуйся git update-ref, git branch, git tag и git symbolic-ref.

## 2. Working tree, index и HEAD

Три важных представления:
1. **HEAD** — текущая checkout-ссылка (обычно symbolic ref на branch).
2. **Index** — staging area, подготовленный snapshot следующего commit.
3. **Working tree** — файлы на диске.

Разделяй:
- modified but unstaged: изменения в рабочем дереве;
- staged: данные index;
- untracked: новый файл, ещё не добавленный в index;
- ignored: подпадает под правила ignore; ignored file всё ещё может быть уже tracked.

git diff сравнивает working tree с index; git diff --cached — index с HEAD; git diff HEAD — совокупность staged и unstaged изменений. До commit нужно просмотреть staged diff.

## 3. Базовый безопасный цикл

1. git status --short --branch
2. git diff и git diff --cached
3. изменить только нужные файлы
4. git add <точные пути>
5. git diff --cached
6. tests и git diff --check
7. commit только после разрешения
8. fetch и compare перед любым push; push только после отдельного разрешения

git pull — это fetch плюс интеграция (merge или rebase); не запускай его на dirty working tree без предварительной оценки. В проекте может быть политика fast-forward-only или обязательной feature branch.

## 4. Важные различия команд

| Команда | Смысл | Основной риск |
|---|---|---|
| git switch | переключает branch | dirty файлы могут мешать или быть затронуты |
| git restore | восстанавливает содержимое working tree/index | может потерять локальные изменения |
| git reset | перемещает текущую branch ref; режимы также меняют index/working tree | переписывание истории и потеря изменений |
| git revert | создаёт новый commit, отменяющий выбранное изменение | может вызвать конфликт, но сохраняет опубликованную историю |
| git merge | объединяет истории и обычно создаёт merge commit | конфликт / нежелательное объединение |
| git rebase | переносит commits на новую базу | меняет commit IDs; опасен для общей опубликованной ветки |
| git cherry-pick | переносит отдельный commit | дублирует изменение в другой ветке |
| git stash | временно откладывает изменения | забытый stash / неочевидное применение |

Не используй команды с похожими именами как взаимозаменяемые. Для опубликованного изменения обычно предпочтительнее revert, а не reset.

## 5. Branches, remotes и upstream

- Local branch — ссылка в refs/heads.
- Remote-tracking branch (например origin/main) — локально сохранённое состояние ветки remote после fetch.
- Upstream — связь локальной branch с remote branch; помогает status/pull/push определить tracking target.
- Remote URL и tracking settings — конфигурация, а не гарантия актуальности сервера.
- После fetch сравнивай состояние с upstream через git log HEAD..@{upstream}, git log @{upstream}..HEAD или git rev-list --left-right --count HEAD...@{upstream}.

origin/main не обновляется без fetch. Локальный HEAD может содержать изменения, которых нет в remote, и наоборот.

## 6. Config, credentials и identity

Git config может задаваться системно, глобально, локально в репозитории и per-worktree. Перед изменением конфигурации проверь scope и происхождение значения через git config --show-origin.

- user.name и user.email определяют author/committer metadata; это не аутентификация.
- Credentials должны передаваться через безопасный credential helper, SSH agent или управляемую OAuth/GitHub App с минимальными scopes.
- Не записывай PAT/password в remote URL или конфигурационные файлы.
- core.autocrlf, .gitattributes и editor settings могут влиять на line endings; не меняй их без анализа diff.
- Alias ускоряют работу, но не должны скрывать разрушительные команды.

## 7. Ignore, attributes и LFS

- .gitignore действует на untracked файлы; он не перестаёт отслеживать уже tracked файл.
- .git/info/exclude и глобальный excludesFile подходят для локального шума, не предназначенного для команды.
- .gitattributes задаёт line endings, diff/merge drivers, export-ignore и clean/smudge filters.
- Git LFS хранит pointer-файлы в Git, а бинарное содержимое — в LFS storage. Нужны установленный клиент, корректные filters и доступ к LFS endpoint.
- Перед включением LFS оцени стоимость storage/transfer, backup и совместимость CI.

## 8. Hooks и подписи

Git hooks запускают локальные scripts на событиях Git. Они не являются автоматически доверенными: проверяй источник и содержимое до включения. pre-commit может создавать локальные hooks; это изменение окружения репозитория и должно быть осознанным.

Подписанные commits/tags помогают проверить происхождение и целостность. Подпись не доказывает качество кода и не заменяет review. Используй GPG или SSH signing, если это принято проектом; приватный signing key не помещай в repo.

## 9. Основные правила для AI-исполнителя

- Сначала inspect, затем план, затем точечное изменение.
- Не теряй чужой staged/untracked state.
- Не выполняй force push и destructive cleanup.
- Перед staging просматривай пути; перед commit — staged diff.
- После операции показывай Git status и тесты.
- Если есть риск потери данных, остановись и предложи recovery plan.

## 10. Официальные источники

- Git reference: https://git-scm.com/docs
- Git data model: https://git-scm.com/docs/gitdatamodel
- Pro Git: https://git-scm.com/book/en/v2
- Reset/restore/revert: https://git-scm.com/docs/git
- Git config: https://git-scm.com/docs/git-config
- Ignore: https://git-scm.com/docs/gitignore
- Attributes: https://git-scm.com/docs/gitattributes
- Git LFS: https://git-lfs.com/
