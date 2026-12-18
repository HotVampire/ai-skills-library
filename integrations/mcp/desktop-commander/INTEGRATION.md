---
id: desktop-commander
name: Desktop Commander Remote
kind: integration
integration_type: remote-desktop-mcp
category: local-automation
summary: Даёт агенту доступ к разрешённому локальному компьютеру для работы с файлами, терминалом и процессами.
source_url: https://desktopcommander.app/help/
status: verified
verification_scope: connection_and_basic_file_terminal_operations_in_current_session
tier: unassessed
rating: null
license: unknown
pricing: unknown
last_checked: "2026-12-18"
last_activity: null
github:
  stars: null
  forks: null
compatibility:
  chatgpt_native: connector
  chatgpt_connector: supported
  mcp_client: supported
  external_runtime: not_required
security:
  permissions: [explicit_device_connection, allowed_filesystem_paths, terminal_execution, process_management]
  review_status: partial
  risk_level: high
evidence:
  - title: Desktop Commander device connection
    url: https://desktopcommander.app/help/devices/connect-computer
    checked_on: "2026-12-18"
    notes: Компьютер ILLEGEAR-RAVEN был доступен в текущей сессии; проверены чтение каталога, создание папок, запись файлов и PowerShell-команды.
---

# Desktop Commander Remote

## Назначение
Связь ChatGPT с локальным компьютером. В текущей сессии устройство ILLEGEAR-RAVEN отображалось как Online; проверены операции с файлами, каталогами и PowerShell.

## Фактически проверено
- просмотр доступных устройств;
- просмотр локальной папки проекта;
- создание вложенных каталогов;
- запись Markdown-файлов;
- запуск PowerShell-команд и получение результата.

## Возможности, не подтверждённые в рамках этого проекта
Не проводился полный аудит всех инструментов, разрешений, политик, настроек доступа и отказоустойчивости. Нельзя считать все операции Desktop Commander автоматически разрешёнными.

## Риски
Terminal и файловые операции могут изменять или удалять пользовательские данные. Использовать минимально необходимый путь, проверять текущий каталог и состояние Git перед массовыми изменениями. Не помещать секреты в репозиторий.

## Ограничения
Работа зависит от того, что компьютер включён, Remote-клиент активен и разрешён доступ к целевой папке. Текущий статус относится к проверке 18.12.2026 и может измениться.
