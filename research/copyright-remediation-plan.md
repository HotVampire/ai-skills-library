# Copyright and licensing remediation plan

**Дата:** 20.12.2026\
**Статус:** план действий; юридические решения не принимаются автоматически.

## Приоритеты

| Priority | Файл / область | Проблема и evidence | Риск | Рекомендуемое действие | Автоматизация | Решение правообладателя / пользователя |
|---|---|---|---|---|---|---|
| Critical | Весь проект; отсутствуют root `LICENSE`/ `NOTICE` | Публичный GitHub repo не содержит общей лицензии; GitHub Docs разъясняет default copyright rules | Пользователи могут ошибочно считать библиотеку открытой; проект не предоставляет общего permission grant | До выбора не называть проект open-source/permissively licensed; добавить ясное сообщение в README; выбрать лицензию только после проверки прав | README/docs update — done; license file — intentionally not created | Да: необходимо подтвердить holder и модель |
| Critical | Все собственные файлы; 155 исходных tracked paths | Git author metadata в истории — Max, но нет assignment, contributor agreement, договора или иного подтверждения исключительных прав | Не установлено, кто имеет право выдавать лицензию; возможны сторонние/служебные материалы | Подтвердить автора/правообладателя каждого класса материалов; проверить трудовые/учебные/подрядные обязательства и происхождение до Git | Автоматическая проверка Git metadata уже есть; правовой титул автоматизировать нельзя | Да |
| High | 25 `skills/**/SKILL.md` + `templates/SKILL.md` | `license: Internal` ошибочно выглядело как лицензия, но не определяет права | Неоднозначное и потенциально вводящее в заблуждение поле | Удалить pseudo-license; хранить SPDX/license только после решения; обновить catalog | Выполнено: 26 полей удалено, каталог пересобран | Для назначения лицензии — да |
| High | `research/scientific-papers.md`, статья Springer CC BY-NC-ND 4.0 | Publisher Rights and permissions явно запрещает sharing adapted material | Текущий summary может потребовать отдельной оценки как независимый пересказ/адаптация | Сохранить библиографию и ссылку; не копировать/переводить текст/таблицы/фигуры; переработку summary согласовать с юристом или заменить нейтральными фактами библиографии | Ссылка/статус внесены в реестр; автоматическое юридическое решение невозможно | Да, если требуется переработка/разрешение |
| High | `research/scientific-papers.md`, arXiv 2503.16416 и 2507.21504 | Secondary sources дают license metadata; точный article version licence не подтверждён первичным правовым источником | Риск ошибочно заявить разрешение на reuse | Считать reuse unverified; проверить точный version/publisher rights или ограничиться ссылкой и цитированием | Частично: реестр маркирует сомнение | При необходимости копирования — да |
| High | `research/scientific-papers.md`, arXiv 2606.05670 | arXiv non-exclusive license to distribute предоставляет права arXiv на distribution, не general reuse permission | Ошибочное понимание публичного preprint как свободного | Не копировать paper/figures; сохранять ссылку, версию и библиографические факты | Внесено в реестр | Нет для ссылки; да для повторного использования текста |
| Medium | Skills metadata `evidence` | У некоторых Skills ссылки присутствуют в теле, но evidence массива пусты | Источники сложно аудитировать и актуализировать | Заполнить evidence для каждого Skill: title, exact URL, checked date, факт/часть workflow, использованная в Skill | Можно автоматизировать поиск ссылок; валидация есть частично | Не требуется для авторских ссылок; отдельная проверка при лицензировании |
| Medium | `research/*.md` и `docs/*.md` | Некоторые документы содержат ссылки, но не формализуют дату/версию, author/rights scope или разделение факта и вывода | Непрозрачное происхождение утверждений и неполная воспроизводимость | Добавить bibliographic header и inline source attribution для существенных claims | Частично через provenance registry | Не требуется, если не заявляется новая лицензия |
| Medium | `requirements.txt`, `.github/workflows/*.yml` | PyYAML и внешние Actions — MIT, но dependency version is a range, actions are references | В будущем изменение dependency/Action может поменять лицензионную картину | На каждом dependency update проверять точную версию, LICENSE, transitive dependencies и source provenance; не vendoring без notices | Provenance audit и dependency review checklist | Нет, если используются на обычных upstream terms |
| Medium | `research/external-skills-registry.md` | У некоторых внешних репозиториев license отсутствует или действует per-directory | Риск принять публичную доступность за право копирования | Сохранять статусы Unknown; проверять каждую конкретную директорию/файл перед адаптацией | Автоматические проверки доступны, но должны быть подтверждены человеком | Да, только при включении материала |
| Low | Все новые assets (если появятся) | Сейчас tracked images/fonts/SVG не найдены; будущие активы могут иметь отдельные terms | Отдельные авторские права и trademark/privacy concerns | Asset provenance register: creator, owner, exact source, licence, changes, attribution, model/property releases where applicable | Можно добавить asset scanner и обязательное поле в PR checklist | Да, если asset создан/заказан внешним автором |
| Low | Release/README metadata | Нет формального third-party notices policy | Attribution может быть потеряно при копировании | Сохранить текущий attribution register и добавить contributor/license checklist | Документация/тестируемые поля | Нет, кроме выбора модели |

## 1. Обязательные решения, без которых нельзя выпускать общую лицензию

1. Подтвердить, кто юридически контролирует авторские права на Skills, scripts, profiles, docs и research.
2. Подтвердить, что автор(ы) вправе выдавать выбранные лицензии и что нет conflicting employment/contractor/education obligations.
3. Определить, допускаются ли коммерческое использование и создание производных Skills.
4. Утвердить раздельную схему: Apache-2.0/MIT для кода и CC BY/CC BY-SA для текстовых материалов — либо иной подход.
5. Отделить third-party citations/components от собственных материалов; не включать их в blanket licence.

## 2. Действия, которые можно выполнять без лицензионного решения

- Оставлять поле license незаполненным, а в catalog показывать unknown.
- Поддерживать точные ссылки, авторов и версии внешних публикаций.
- Не копировать upstream files, чужие Skills, изображения и шрифты без проверки разрешения.
- Добавлять исходные лицензии и NOTICE при будущем законном включении стороннего материала.
- Запускать machine checks на отсутствие provenance records, malformed URLs, duplicate paths и unknown license status.
- Не заявлять, что проверка provenance означает legal clearance.

## 3. Решения по научным статьям

Для CC BY-NC-SA источника нельзя использовать материал коммерчески и адаптация должна распространяться под той же или совместимой лицензией. Для CC BY-NC-ND запрещено распространять адаптированный материал. Для arXiv non-exclusive licence публичное право повторного использования не следует из права arXiv на distribution. В текущем дереве нет полного текста/изображений статей; этот вывод относится к лицензированию возможного повторного использования, а не к самому факту библиографической ссылки.

## 4. Acceptance criteria перед утверждением общей лицензии

- [ ] Сформирован пофайловый список авторов и правообладателей, подтверждённый владельцем проекта.
- [ ] Подтверждено происхождение материалов вне Git (история черновиков, исходные документы, contributions).
- [ ] Подтверждено отсутствие чужих/служебных/конфиденциальных материалов либо получено разрешение.
- [ ] Выбрана лицензия для кода и текстов.
- [ ] Проверены все исключения third-party assets, papers, snippets and dependencies.
- [ ] Утверждены LICENSE, NOTICE и contributor policy уполномоченным владельцем.
- [ ] README и catalog корректно описывают правовой статус.
- [ ] Независимый юридический review завершён, если планируется публичная/коммерческая дистрибуция.

**Сейчас ни один LICENSE/NOTICE не создан, и никакая общая лицензия не объявлена.**



## Additional finding: local Git objects

- **Priority:** Low.
- **Object:** the local `.git/objects` database contains 28 unreachable blobs.
- **Evidence:** `git fsck --full` exits with code 0; all 28 objects are Markdown text whose first lines identify project research/report documents; no dangling commit or tree was found.
- **Risk:** the local object database retains older document variants outside current refs. They are not part of the `main` commit tree and are not sent by a normal push, but they remain in the local object database.
- **Action:** leave them unchanged until the repository owner decides otherwise. Do not run `git gc`, prune, or delete objects as part of this audit. Exact source paths for individual blobs are not confirmed.
- **Automation:** the audit classifies unreachable objects as `WARNING`.
- **Approval required:** not for recording the finding; separate approval is required before cleanup.


## Medium-priority content-integrity finding

- **File:** `evaluations/skill-scenarios.json`.
- **Issue:** the 25 existing smoke scenarios had many Russian prompts and pass criteria replaced by question-mark placeholders, making the text unreadable while leaving JSON syntax valid.
- **Evidence:** repository-wide UTF-8 scan found replacement-marker runs in the prompt, expected outcome, pass criteria and safety invariant fields.
- **Risk:** evaluators could not reliably understand or execute the written scenarios; a syntax-only JSON check did not detect the problem.
- **Fix:** reconstructed all 25 prompts, expected outcomes, pass criteria and safety invariants in clear English while preserving scenario IDs, one scenario per Skill, and every `execution_status: not_run` value.
- **Verification:** added a regression test to detect replacement characters and runs of four or more question marks; full unit suite is rerun before publication.
- **Automatic:** yes, text-integrity regression test now checks scenario content.
- **Rightsholder/user approval:** not needed for restoration of unreadable project-authored test descriptions; no licence or attribution claim was added.
