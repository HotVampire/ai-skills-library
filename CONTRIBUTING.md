# Правила добавления и обновления записей

## Добавление Skill

1. Определи направление и создай каталог skills/<category>/<subcategory>/<skill-id>/.
2. Скопируй templates/SKILL.md в SKILL.md.
3. В front matter укажи обязательные Agent Skills fields: name и description.
4. name должен быть lowercase kebab-case, длиной 1–64 символа, без двойных/краевых дефисов и совпадать с именем папки.
5. description должен быть непустым (до 1024 символов) и объяснять назначение и случаи активации.
6. Use optional Agent Skills fields only for their documented purpose. `license` may be set only when the rights-holder, scope, and permission are confirmed. `Internal` is not a licence. All metadata values must be strings.
7. В metadata укажи внутренний id, kind=skill, category, display_name, summary, status, tier, pricing, source и сведения о безопасности.
8. Заполни 6 compatibility dimensions в metadata.compatibility_matrix: agent_skills, chatgpt_native, chatgpt_connector, mcp_client, external_runtime, local_gui_cli. Следуй docs/compatibility.md.
9. Evidence record содержит title, checked_on (ISO date), notes и опциональный url.
10. Заполняй только фактически подтверждённые сведения. Если данные неизвестны — используй пустую строку/unknown.
11. Новая внутренняя карточка начинается с draft; внешний кандидат — candidate.
12. Для каждого Skill создай сценарий в evaluations/skill-scenarios.json или обоснуй, почему сценарий объективно невозможен.
13. Проведи независимую проверку безопасности и совместимости.
14. Запусти генератор, unit tests и full audit.
15. Commit/push выполняй только в пределах отдельного разрешения пользователя.

## Lifecycle и доказательства

- draft: карточка создана, практическая проверка ещё не пройдена.
- reviewed: независимый статический/содержательный review выполнен и доказан.
- tested: сценарий реально запускался в указанной среде; сохранены фактический output, критерии и дата.
- verified: выполнен весь применимый набор review/tests/security/compatibility; blockers устранены.
- not_run или scenario record не является tested.
- не менять status до появления соответствующих evidence.
- см. docs/skill-quality-standard.md и docs/evaluation.md.

## Общие правила репозитория

Перед изменением кода изучи локальные инструкции, Git status, дерево проекта и acceptance criteria. Сохраняй существующие изменения и соблюдай rules/:
- repository-workflow.md — цикл работы;
- git-safety.md — безопасные Git-операции;
- code-change-policy.md — политика изменений кода;
- repository-quality.md — качество и инструменты;
- repository-security.md — секреты и supply-chain;
- release-policy.md — версии и публикация.

## Что обязательно указывать

- канонический name и точный display name;
- назначение, активацию, входы и выходы;
- первоисточник и дату проверки, если есть external upstream;
- Set a licence only when the applicable permission and source are verified; otherwise leave `license` absent and record the unknown status in the provenance registry.
- совместимость: Agent Skills format, ChatGPT, connector, MCP client, external runtime и local GUI/CLI — независимо;
- оценку качества и обоснование, если запись получила рейтинг;
- ограничения, риски, инструменты и безопасные проверки.

## Запрещено

- придумывать количество stars, forks, downloads, цены или дату последнего релиза;
- называть prompt из чата готовым сторонним репозиторием;
- считать ChatGPT connector generic MCP server без подтверждения;
- выдавать README за подтверждение всех возможностей;
- копировать чужие материалы без проверки лицензии и атрибуции;
- помещать токены, пароли, cookies, приватные URL и персональные данные в репозиторий;
- считать популярность доказательством качества;
- повышать статус до verified без теста и evidence.


## Copyright, provenance and attribution

AI Skills Library is a personal knowledge collection. Do not claim authorship or rights in material merely because it is catalogued, stored locally or committed to Git.

- Preserve the original author, copyright holder, source URL and licence as separate facts. Unknown values stay unknown.
- Check the exact upstream repository, file/folder, version and LICENSE/NOTICE. A repository root licence does not automatically cover every contributed file.
- Do not use source_type: internal as an authorship or permission marker. The legacy field is set to unknown; the current provenance registry defaults to unknown unless evidence is recorded.
- Keep the source URL and licence URL in separate fields. A link is not a licence or storage permission.
- Separate storage, modification, redistribution, commercial-use and derivative-work permissions.
- Do not apply a future project-wide licence to third-party Skills, prompts, articles, images, examples or code.
- If a useful item has unknown rights, preserve the reference and review note; do not remove it automatically or mark it public domain.
- The current register is research/library-materials-registry.json; run py scripts/library_registry.py --build --check and the full repository audit.
- research/content-provenance-registry.json and scripts/provenance_audit.py are a Phase 3.2 historical snapshot/tool. Do not regenerate the snapshot for current governance.
- The registry validates technical traceability, not legal rights or title.

## Проверки

    py scripts/build_catalog.py
    py scripts/build_catalog.py --check
    py scripts/search_catalog.py GitHub --kind skill
    py -m unittest discover -s tests -v
    py scripts/audit_repo.py --full
    py scripts/audit_repo.py --full --json
    py scripts/library_registry.py --check --json
    git diff --check

## Проверка обновлений и оценки

Для активных проектов рекомендуется ревизия раз в 90 дней, для быстро меняющихся — чаще. Дата last_checked не обновляется автоматически. Если критерии не проверены, оставляй rating пустым и tier unassessed.
