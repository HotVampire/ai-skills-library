# Аудит авторского права, лицензирования и атрибуции

**Дата проверки:** 20.12.2026\
**Репозиторий:** [HotVampire/ai-skills-library](https://github.com/HotVampire/ai-skills-library)\
**Снимок:** ветка `main`, исходный HEAD `b9e315c4f952f04a26a148108c16954f942ae4ac`\
**Статус:** инвентаризация и документальная проверка выполнены; правообладатель и лицензия проекта не подтверждены.

> Это технический аудит происхождения и лицензионных свидетельств, а не юридическое заключение. Наличие ссылки, публичного репозитория или записи LICENSE в upstream не означает автоматически, что содержимое было скопировано или что у проекта есть право его распространять.

## 1. Итог

У репозитория нет корневых файлов `LICENSE` и `NOTICE`. В истории Git имеются три коммита; авторские поля коммитов указывают на `Max <orlovv200443@gmail.com>`. Это подтверждает только записанные Git метаданные. Они не устанавливают юридического автора, работодателя/заказчика, передачу исключительных прав или право выдавать лицензию от имени всех возможных авторов.

В исходных 25 Skills и шаблоне было указано `license: Internal`. Это значение не является SPDX-идентификатором и не является текстом лицензии. Оно не сообщает, кому принадлежат права и какие действия разрешены. В ходе аудита это поле удалено из всех 25 `SKILL.md` и `templates/SKILL.md`; каталог пересобран. Отсутствие поля не назначает материалу новую лицензию: права остаются неустановленными.

При ручном просмотре не обнаружено включённых целиком сторонних Skills, скопированных пакетов кода, картинок, SVG, шрифтов или диаграмм. Найдены ссылки на внешние документы, статьи и репозитории, одна runtime-зависимость PyYAML и два GitHub Actions. Последние не включены в репозиторий как исходный код. Это не заменяет similarity scan, историю происхождения исходных файлов до Git и проверку каждого внешнего источника на случай скрытых фрагментов.

**Главный вывод:** на данный момент нельзя объявлять всю библиотеку MIT, Apache-2.0, CC BY или иной единой лицензией. Нельзя также утверждать, что все права принадлежат одному лицу. До подтверждения правообладателя проект не предоставляет пользователям общего разрешения на копирование, изменение, коммерческое использование или перераспространение собственных материалов. GitHub отдельно указывает, что без лицензии действуют обычные авторско-правовые ограничения; просмотр/форк на GitHub не равен универсальному разрешению на повторное использование ([GitHub Docs — Licensing a repository](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository)).

## 2. Объём и инвентаризация

Перед аудитом проверены `git status`, активная ветка, локальный HEAD и `origin/main`. Все они были синхронизированы на `b9e315c`, рабочая копия была чистой. В ходе Phase 3.2 добавлены технический инструмент и документы аудита; актуальный полный перечень находится в `content-provenance-registry.json`.

Проверены все отслеживаемые файлы исходного снимка и новые артефакты Phase 3.2, а не только `skills/`:

| Область | Что включено в проверку |
|---|---|
| Skills | 25 файлов `SKILL.md`, шаблон и README-категории |
| Agents | 12 профилей, матрица Skills и README |
| Rules / orchestration | 6 политик, quality gates, routing |
| Integrations | 3 описания подключённых продуктов и индексные README |
| Docs | архитектура, проектное задание, methodology, quality/evaluation, compatibility |
| Research | обзоры, реестры внешних проектов, Git/GitHub, MCP, научные работы и отчёты фаз |
| Code / configuration | Python-скрипты, unit tests, GitHub Actions, требования и Git-конфигурация |
| Machine-readable data | CATALOG, `catalog/index.json`, evaluation scenarios и provenance registry |

В исходном снимке было 155 файлов: 142 Markdown, 5 Python, 2 JSON, 2 YAML и 4 текстовых файла конфигурации/манифестов. К исходному дереву добавлены скрипт аудита происхождения и 5 запрошенных артефактов Phase 3.2. Итоговое число файлов и распределение по типам в момент проверки воспроизводимо вычисляются из реестра.

В отслеживаемом дереве не обнаружены изображения, SVG, шрифты и бинарные медиафайлы. `.venv` является локальным игнорируемым окружением и не отслеживается Git; его содержимое не является частью публикуемого дерева.

## 3. Методология и пределы доказательств

1. Проверены Git status/branch/HEAD/remote и история коммитов. Для файлов в реестре сохраняются наиболее свежие Git author metadata, если они доступны.
2. Инвентаризированы все Git-tracked и незамаскированные untracked-файлы; игнорируемое виртуальное окружение исключено.
3. Текстовые материалы прочитаны по категориям; для Skills проверены YAML front matter, тело, разделы источников и metadata evidence.
4. Ссылки и лицензии сторонних проектов сверены с официальными репозиториями/документацией, где это было возможно. Для отдельных статей права проверены по странице издателя или arXiv. Вторичные каталоги не считаются достаточным доказательством лицензии.
5. Отдельно проверены dependency manifest и actions references. Ни PyYAML, ни исходники Actions не vendored в репозитории.
6. Выполнен ручной поиск включённых сторонних текстов/фрагментов; автоматический similarity/plagiarism scan не запускался.
7. Реестр проверяет схему, уникальность путей, формат URL и полноту покрытия. Это контроль прослеживаемости, а не автоматическое юридическое заключение.

**Что не доказывает этот аудит:** Git author не удостоверяет действительного автора или обладателя исключительных прав; отсутствие найденного совпадения не доказывает отсутствие заимствования; ссылка на документ не означает разрешение его копировать; отсутствие LICENSE в upstream не означает лицензию MIT или public domain.

## 4. Происхождение материалов

Поле `origin_type` в реестре описывает происхождение содержимого, а не правообладателя. Значение `Original` означает, что текст/код выглядит как проектная разработка по проверенной истории и ручному осмотру. Оно не означает, что исключительные права подтверждены. Значение `Referenced` означает собственный текст, опирающийся на внешние источники. В реестре автор и правообладатель разделены: `author` может содержать Git commit metadata; `copyright_holder` оставлен `null`, поскольку подтверждающего документа нет.

| Категория | Результат ручной проверки |
|---|---|
| Original | Проектные Skills, роли, правила, скрипты, тесты, шаблоны и часть документов. Права и реальный автор требуют подтверждения. |
| Adapted | Подтверждённых адаптированных копий сторонних файлов/Skills не найдено. |
| Referenced | Исследования, интеграционные карточки, source-driven Skills, workflows и dependency references. Текстовые формулировки проекта отделены от ссылок на первоисточники. |
| Third-party | Не обнаружены целые сторонние файлы кода, Skills, изображения или шрифты. Внешние actions и PyYAML используются как зависимости, но не включены исходниками. |
| Unknown / Unverified | Отдельное происхождение файла не удалось установить; дополнительно, юридический правообладатель и лицензия собственных проектных файлов остаются неподтверждёнными даже для категории Original. |

Точные количества по категориям приводятся в машинном реестре `origin_type_counts`. Они не должны интерпретироваться как число файлов, права на которые уже доказаны.

## 5. Проверка Agent Skills

Проверены все 25 Skills индивидуально. Установлено следующее:

- Skills содержат оригинальные пошаговые процедуры, ограничения, критерии качества и примеры, сформулированные в структуре этой библиотеки.
- Несколько Skills явно ссылаются на первичную документацию: Agent Skills specification, Git/GitHub, Python, OpenAPI, OWASP, W3C, ISTQB, PyYAML/OpenPyXL, SymPy/NumPy/SciPy, MCP и документацию провайдеров runtime.
- В `ui-ux-design-critique` внешний `Owl-Listener/designer-skills` указан как источник обнаружения/сопоставления; metadata прямо заявляет, что исходный текст не копировался.
- У ряда Skills поле metadata evidence было пустым, хотя ссылки присутствовали в теле; это зафиксировано как улучшение качества атрибуции.
- Внешние Skills не скачивались в репозиторий. В ручном просмотре не найдено дословно скопированных SKILL.md.

**Изменение:** удалено 26 значений `license: Internal` (25 Skills + шаблон). Поле лицензии Agent Skills необязательно; пока лицензия собственных материалов не согласована, его безопаснее не заполнять псевдолицензией. Сгенерированный каталог показывает `unknown`, а не делает вывод о свободном использовании.

## 6. Сторонние источники и лицензии

### 6.1 Код и инструменты

| Источник | Проверенное условие | Фактическое использование в проекте |
|---|---|---|
| [PyYAML](https://github.com/yaml/pyyaml) | MIT; локальная установленная версия 6.0.5; `requirements.txt` задаёт диапазон `>=6.0,<7.0` | Runtime dependency; исходники PyYAML не vendored |
| [actions/checkout](https://github.com/actions/checkout) | MIT, GitHub Inc. and contributors | Workflow reference с commit SHA; код action не копируется |
| [actions/setup-python](https://github.com/actions/setup-python) | MIT, GitHub Inc. and contributors | Workflow reference с commit SHA; код action не копируется |
| [Agent Skills reference repository](https://github.com/agentskills/agentskills) | Apache-2.0 для кода/спецификации; CC-BY-4.0 для документации | Используется формат и терминология стандарта, не текст стороннего Skill |
| [MicrosoftDocs/Agent-Skills](https://github.com/MicrosoftDocs/Agent-Skills) | CC-BY-4.0 для документации; отдельный `LICENSE-CODE` MIT для кода | Ссылка и reference, не скопированная коллекция |
| [Owl-Listener/designer-skills](https://github.com/Owl-Listener/designer-skills) | MIT, copyright MC Dean | Источник обнаружения; копирование материалов не выявлено |
| [AlpaZZ/office-agent-skills](https://github.com/AlpaZZ/office-agent-skills) | MIT, copyright AlpaZZ | Упомянут как кандидат; файлы/код не копировались |
| [github/awesome-copilot](https://github.com/github/awesome-copilot) | MIT, GitHub Inc. | Каталог обнаружения; содержимое не включалось |
| [microsoft/skills](https://github.com/microsoft/skills) | MIT, Microsoft Corporation | Каталог обнаружения; содержимое не включалось |
| [modelcontextprotocol/registry](https://github.com/modelcontextprotocol/registry) и [servers](https://github.com/modelcontextprotocol/servers) | Переходная схема: новые code/spec contributions Apache-2.0, документация (кроме спецификаций) CC-BY-4.0, часть старых работ остаётся MIT | Ссылки и описания; исходники не копировались |

Отсутствие корневого LICENSE в репозитории не позволяет автоматически считать весь репозиторий свободно распространяемым. Для `anthropics/skills` обнаружены лицензии в отдельных подпапках (например, Apache-2.0), но общий root LICENSE отсутствует в проверенном представлении; проверка каждой папки обязательна. Для `vercel-labs/agent-skills`, `openai/skills` и `openai/plugins` общий license file не подтвердился. Это не препятствует ссылаться на репозитории, но не даёт разрешения копировать их материалы.

### 6.2 Научные статьи

`research/scientific-papers.md` включает обзоры/выводы по шести публикациям. Проверка лицензии статьи и связанного программного кода выполнялась отдельно:

- Mohammadi et al., *Evaluation and Benchmarking of LLM Agents: A Survey* (2025), DOI 10.1145/3711896.3736570; запись arXiv 2507.21504. Во вторичных индексах указана CC BY 4.0, однако полное подтверждение publisher/версии конкретного preprint не зафиксировано как доказательство для повторного использования текста. В реестре права на копирование текста/изображений не считаются подтверждёнными.
- Yehudai et al., *Survey on Evaluation of LLM-based Agents* (2025), arXiv:2503.16416; опубликована более поздняя версия статьи в Findings of ACL 2026. Вторичные страницы указывают CC BY-NC-SA 4.0 для preprint; точная применимость к версии и опубликованной статье требует отдельной проверки. В реестре широкие права на перераспространение не подтверждены.
- Zhu et al., *MultiAgentBench* (2025; v2 от 18.11.2026): arXiv показывает CC BY-NC-SA 4.0. Эта лицензия требует атрибуции, запрещает коммерческое использование и требует ShareAlike для адаптаций.
- Emde et al., *MASEval* (2026): сама статья указана под CC BY 4.0; отдельный MASEval software project заявляет MIT. Лицензии статьи и исходного кода нельзя смешивать.
- Nageshwaran et al., *Large language model agent evaluation and benchmarking...* (2026; version of record 08.12.2026): издатель прямо указывает CC BY-NC-ND 4.0. Условия разрешают некоммерческое распространение с атрибуцией, но не распространение адаптированного материала.
- Fu et al., *Do More Agents Help?* (2026; v2 от 09.10.2026): выбранная запись arXiv показывает non-exclusive license to distribute, которая даёт arXiv разрешение на распространение, но не выдаёт всем читателям универсальную лицензию на копирование/адаптацию.

В этом репозитории используются библиографические ссылки и авторские краткие summaries, а не PDF, изображения, таблицы или исходный текст статей целиком. Для статьи CC BY-NC-ND оставлен высокий remediation item: сохранить ссылку/библиографические факты, а интерпретирующую часть дополнительно перепроверить как самостоятельный текст, не копировать и не переводить фрагменты статьи.

## 7. Сравнение лицензий проекта

### Рекомендуемая модель (требует решения правообладателя)

- **Код и скрипты:** Apache-2.0 — предпочтительный кандидат, если правообладатель желает permissive reuse с явной патентной лицензией. MIT — более короткая и простая альтернатива, но без отдельной патентной гранты.
- **Skills, профили, инструкции, документация и авторские исследования:** CC BY 4.0 — предпочтительный кандидат, если разрешены коммерческое использование и производные работы при атрибуции. CC BY-SA 4.0 подходит, только если правообладатель сознательно хочет ShareAlike для адаптаций.
- **Визуальные материалы:** отдельная запись на каждый файл; применять лицензию можно только после подтверждения авторства/разрешения. На дату аудита таких материалов в tracked tree не найдено.
- **Сторонние материалы:** исключать из blanket license; сохранять собственные лицензии, уведомления, NOTICE и указания об изменениях. Для материалов без лицензии не предполагать разрешение на копирование.

Creative Commons прямо рекомендует не использовать CC-лицензии как лицензию программного обеспечения, поскольку они не предназначены для специфических вопросов исходного кода и патентов ([CC FAQ](https://creativecommons.org/faq/#can-i-apply-a-creative-commons-license-to-software)). CC BY 4.0 разрешает адаптации и коммерческое использование при корректной атрибуции и указании изменений; CC BY-SA добавляет ShareAlike. См. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) и [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

**Решение не принято и не опубликовано.** До подтверждения владельца прав нельзя создавать `LICENSE`, `NOTICE`, `COPYRIGHT` или добавлять лицензию в front matter.

## 8. Автоматизация и контроль

Добавлен `scripts/provenance_audit.py`, который:
- строит file-level реестр для tracked и незамаскированных untracked файлов;
- извлекает названия, типы, внешние URL и Skill/Integration evidence;
- отделяет происхождение от поля лицензии;
- хранит правообладателя как `null`, если документального подтверждения нет;
- проверяет полноту покрытия, уникальность путей, структуру записей и корректность URL;
- явно отклоняет `Internal` как псевдолицензию.

Реестр не проверяет фактическое содержание лицензии в сети на каждом запуске и не определяет юридическую совместимость автоматически. Неизвестные лицензии остаются неизвестными. Результат check не равнозначен legal clearance.

## 9. Известные риски

1. Не подтверждены юридический правообладатель оригинальных материалов и возможность лицензирования от имени всех авторов.
2. Нет корневой лицензии и NOTICE; публичная доступность репозитория не даёт универсального права reuse.
3. У всех 25 Skills и project docs собственная лицензия не установлена; это не должно маскироваться значением `Internal`.
4. Для части научных статей и версий условия reuse не подтверждены первичным правовым источником; одна статья имеет restrictive CC BY-NC-ND 4.0.
5. Вручную не обнаружены копии сторонних файлов, но similarity scan и проверка до истории Git не проводились.
6. Не все первичные ссылки в Skills были отражены в metadata evidence; требуется постепенное улучшение карточек.
7. Git author metadata не подтверждает copyright ownership или assignment.

## 10. Что требует решения пользователя

- Подтвердить реального правообладателя собственных материалов и его право выдавать лицензию на код, Skills и тексты.
- Уточнить, создавались ли какие-либо материалы в рамках трудовых/учебных/подрядных отношений или с использованием чужих закрытых материалов.
- Выбрать лицензирование кода (Apache-2.0 или MIT) и контента (CC BY 4.0 или CC BY-SA 4.0) либо оставить проект без общей лицензии.
- Разрешить или не разрешать коммерческое использование Skills/документации и адаптацию.
- Решить, нужна ли отдельная процедура согласия contributors и ведения NOTICE/third-party notices.

## 11. Источники права и первичные ссылки

- [GitHub Docs — Licensing a repository](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository)
- [MIT License — OSI](https://opensource.org/license/mit)
- [Apache License 2.0 — Apache Software Foundation](https://www.apache.org/licenses/LICENSE-2.0)
- [CC BY 4.0 — Legal Code](https://creativecommons.org/licenses/by/4.0/legalcode)
- [CC BY-SA 4.0 — Legal Code](https://creativecommons.org/licenses/by-sa/4.0/legalcode)
- [The Unlicense — OSI](https://opensource.org/license/Unlicense)
- [SPDX License List](https://spdx.org/licenses/)
- [Agent Skills specification](https://agentskills.io/specification)
- [arXiv non-exclusive distribution licence](https://arxiv.org/licenses/nonexclusive-distrib/1.0/license.html)
- [Springer article rights and permissions](https://link.springer.com/article/10.1007/s10462-026-11678-4)



## 12. Summary metrics and Git object database findings

The registry contains **161 file-level records**: 109 `Original`, 52 `Referenced`, 0 `Adapted`, 0 included `Third-party` files, and 0 files with an unknown origin category. This is a content-origin classification, not proof of legal rights. For **all 161/161 files**, `copyright_holder` and the project's own `license` remain `null` because no documentary evidence of ownership or licensing authority was available.

The registry catalogues **450 unique URLs**. Licence/rights metadata is recorded for 22 of those URLs; three upstream root-level statuses remain explicitly unknown. The six scientific works name **42 distinct authors**. Three article licences were confirmed from primary sources, two CC-licence indications remain secondary and version-specific rights are not confirmed, and the sixth item has only an arXiv non-exclusive distribution grant. The 450 URLs have not all been checked for HTTP availability, and the count does not mean each link is a primary source.

Git metadata contains one principal commit identity, `Max <orlovv200443@gmail.com>`. This is commit-author metadata, not proof of legal authorship or copyright ownership.

`git fsck --full` exited with code 0 and reported **28 unreachable blob objects**; no dangling commits or trees were found. The first lines of all 28 objects identify research/report Markdown documents from this project. They appear consistent with intermediate versions of documentation created during earlier staged-file normalization. They are not reachable from `main` and are not part of the published tree. No cleanup or pruning was performed. The exact mapping of each old blob to its current file path has not been established. The repository audit reports this condition as a `WARNING`.
