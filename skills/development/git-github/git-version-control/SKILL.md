---
name: git-version-control
description: Manages Git repositories safely across working trees, staging, branches, remotes and history. Use for repository inspection, commits, merges, rebases, conflict resolution, tags, bisect, worktrees and recovery from mistakes.
license: Internal
compatibility: Portable Agent Skills package. Requires a host that provides Git CLI or an equivalent Git client; command availability and OS-specific syntax must be checked before use.
metadata:
  id: git-version-control
  kind: skill
  category: development
  subcategory: git-github
  display_name: Git и управление версиями
  summary: Безопасное выполнение базовых и продвинутых Git-операций, работа с историей и восстановление.
  source_type: internal
  source_url: ""
  upstream_repository: ""
  status: draft
  tier: unassessed
  rating: ""
  rating_rationale: ""
  priority: high
  pricing: local-free
  last_checked: ""
  last_activity: ""
  github_stars: ""
  github_forks: ""
  compatibility_matrix: '{"agent_skills":"supported","chatgpt_native":"manual-loading","chatgpt_connector":"optional","mcp_client":"not-applicable","external_runtime":"optional","local_gui_cli":"recommended"}'
  security_review_status: not_reviewed
  security_risk_level: medium
  tags: '["git","version-control","branching","recovery","history"]'
  evidence: '[]'
---

# Git и управление версиями

## Назначение
Давать воспроизводимый способ исследовать и изменять Git-репозиторий, сохраняя пользовательские изменения, историю и согласованность локальной и удалённой ветвей.

## Когда использовать
- Работа с локальным или удалённым Git-репозиторием.
- Анализ staged, unstaged и untracked изменений.
- Создание веток, коммитов, merge/rebase, тегов и worktree.
- Разрешение конфликтов и восстановление после ошибочных операций.
- Проверка истории и происхождения изменений.

## Когда не использовать
- Для изменения GitHub Issues, Pull Requests, rulesets или разрешений — используй GitHub Repository Management.
- Для публикации, force push, удаления веток или переписывания опубликованной истории без явного разрешения.
- Когда Git-клиент или целевой репозиторий недоступен и состояние нельзя проверить.

## Входные данные
Цель операции, путь к репозиторию, текущая ветка, известный remote/branch, ограничения пользователя, рабочие изменения и наличие резервной копии при рискованных операциях.

## Процесс
1. Preflight: проверь git rev-parse --show-toplevel, git status --short --branch, git branch -vv, git remote -v и git log -5 --oneline --decorate. Не предполагай, что origin/main совпадает с локальным состоянием.
2. Изучи локальные инструкции проекта (AGENTS.md, README, CONTRIBUTING, SECURITY, правила и документы архитектуры).
3. Осмотри git diff, git diff --cached и список untracked. Зафиксируй чужие и незавершённые изменения; не включай их в свою область работы.
4. Используй git show, git log --graph --decorate, git blame, git tag --list, git branch -a для понимания истории и ветвей.
5. Перед staging просматривай точные пути. Предпочитай git add <path> общему git add -A, если в рабочем дереве есть чужие изменения.
6. Перед commit проверь staged diff и убедись, что пользователь разрешил commit. Сообщение должно описывать изменение и соответствовать принятой конвенции проекта.
7. Для синхронизации сначала fetch и сравнение; не выполняй pull/rebase поверх незакоммиченной работы. Не делай push без отдельного разрешения.
8. Для конфликтов выясни базу и стороны конфликта, открой каждый конфликтный файл, сохрани намерение обеих сторон и запусти релевантные тесты.
9. Для восстановления сначала диагностируй: git reflog, git log --all --reflog, git fsck --full, git show <object>. До изменения refs сохрани найденный commit через новую recovery-ветку только после согласования безопасного действия.
10. Заверши операцию повторной проверкой git status, git diff --check, тестов и фактического состояния refs.

## Используемые инструменты
Git CLI: status, diff, show, log, branch, switch, fetch, merge, rebase, cherry-pick, revert, restore, stash, reflog, fsck, bisect, worktree, tag, ls-files и check-ignore. Используй только реально доступные команды и опции.

## Результат
План операции, перечень затронутых refs/файлов, итоговый Git status, diff, выполненные проверки и явно отмеченные действия, которые не выполнялись.

## Контроль качества
- Нет случайных удалений, untracked- или ignored-файлов в staging.
- Локальная и удалённая история не переписана без разрешения.
- Конфликты разрешены с сохранением смысла.
- Все операции подтверждаются Git status/log/diff.
- Commit/push/tag/release выполнены только при наличии разрешения.

## Ограничения и безопасность
Без явного разрешения запрещены git reset --hard, git clean -fdx, массовый git restore, git push --force, git branch -D, удаление тегов и операции, переписывающие опубликованную историю. Команды restore, reset, stash, rebase и checkout могут скрыть или уничтожить незакоммиченные изменения: сначала диагностируй и сохраняй данные. Не печатай credentials и содержимое файлов с секретами. Не считай git fsck заменой резервному копированию.

## Примеры
**Правильно:** сначала проверить git status --short --branch, затем точечно изучить diff и выполнить git add src/fix.py только после проверки конкретного файла.

**Неправильно:** запустить git add -A, commit и push без просмотра чужих файлов и без разрешения публикации.

## Источники
- Git Reference: https://git-scm.com/docs
- Pro Git, Git Internals: https://git-scm.com/book/en/v2/Git-Internals
- Git Data Model: https://git-scm.com/docs/gitdatamodel
- Git Maintenance and Data Recovery: https://git-scm.com/book/en/v2/Git-Internals-Maintenance-and-Data-Recovery
- Git worktree: https://git-scm.com/docs/git-worktree
