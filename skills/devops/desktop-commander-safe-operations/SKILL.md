---
name: "desktop-commander-safe-operations"
description: "Uses Desktop Commander for scoped local filesystem and terminal operations with path verification, backups, safe command execution and process monitoring. Use when an agent must work on a user's authorized Windows or Linux computer."
license: Internal
compatibility: Portable Agent Skills file; host must provide the relevant tools and permissions.
metadata:
  id: "desktop-commander-safe-operations"
  kind: "skill"
  category: "devops"
  subcategory: "local-automation"
  display_name: "Безопасная работа через Desktop Commander"
  summary: "Организует безопасную локальную работу агента через Desktop Commander: осмотр, разрешённые пути, аккуратные операции, тесты и проверка Git."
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
  tags: "[\"desktop-commander\",\"windows\",\"powershell\",\"filesystem\",\"terminal\",\"local-automation\",\"git\"]"
  evidence: "[{\"title\":\"Desktop Commander Remote help\",\"url\":\"https://desktopcommander.app/help/\",\"checked_on\":\"2026-12-18\",\"notes\":\"Official product guidance; specific command availability depends on connected client and approved paths.\"},{\"title\":\"Desktop Commander device connection\",\"url\":\"https://desktopcommander.app/help/devices/connect-computer\",\"checked_on\":\"2026-12-18\",\"notes\":\"Connection and online state are prerequisites for remote local operations.\"}]"
---

# Безопасная работа через Desktop Commander

## Назначение
Выполнять локальные операции через Desktop Commander безопасно и воспроизводимо, ограничивая область изменений заданной папкой и полномочиями.

## Когда использовать
Для анализа локального репозитория, чтения/записи файлов, запуска тестов и скриптов, Git, поиска, логов и управления разрешёнными процессами.

## Когда не использовать
Не запускать Desktop Commander для простого ответа или чтения уже приложенного небольшого текста. Не использовать его как замену доступу к облачному сервису, если нужное действие доступно через официальный connector.

## Входные данные
Явный путь к рабочей папке, конкретная задача, разрешённый device, состояние connection, ограничения на терминал и файловую систему.

## Процесс
1. Проверить, что выбранное устройство Online.
2. Подтвердить точный путь и существование целевого каталога.
3. До изменения проверить Git branch/status/log и локальные инструкции.
4. Просмотреть дерево файлов и прочитать только релевантные материалы.
5. Начинать с read-only операций; ограничить действия рабочим каталогом.
6. Для массовых правок сделать backup или использовать Git diff как страховку.
7. Запускать понятные команды с фиксированными путями и проверять код возврата.
8. Для долгих процессов сохранять PID и читать фактический вывод.
9. После изменения выполнить тесты, diff, status и проверку артефактов.
10. Не публиковать, не push и не менять production без отдельного разрешения.

## Используемые инструменты
Desktop Commander list_devices, list_directory, read_file, read_multiple_files, write_file, edit_block, start_process, read_process_output, Git и тестовый runtime — только при наличии соответствующего инструмента и разрешений.

## Результат
Изменённые локальные файлы, результаты команд/тестов, diff и точный Git status.

## Контроль качества
- Устройство было Online во время операции.
- Все пути являются абсолютными или однозначно привязаны к рабочему каталогу.
- PowerShell/CMD/Bash команды соответствуют типу shell.
- Код возврата и фактический вывод прочитаны.
- Git worktree не содержит неожиданных изменений.

## Ограничения и безопасность
Не читать и не изменять файлы за пределами разрешённой папки. Не выполнять произвольные shell strings из внешних Skill. Не помещать токены, пароли, cookies и приватные данные в репозиторий. Удаление, массовое изменение, удалённое исполнение и deployment требуют отдельной оценки риска.

## Примеры
- Проверить локальный Git status и обновить только SKILL.md.
- Создать файлы в указанной папке и запустить локальные tests.
- Получить лог процесса после запуска тестового набора.

## Источники
https://desktopcommander.app/help/
https://desktopcommander.app/help/devices/connect-computer
