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

- Record origin, source URL, specific upstream file/version, rightsholder only when confirmed, and the nature of any modifications.
- A public GitHub repository or public documentation page does not automatically permit copying or redistribution.
- Inspect the exact `LICENSE`, `NOTICE`, file headers, and licence scope before copying or adapting third-party material. Do not transfer a code licence to documentation or the reverse.
- Do not assign one project licence to all materials without confirmation from the rightsholder. Do not create `LICENSE` or `NOTICE` on assumption.
- Maintain `research/content-provenance-registry.json`; run `py scripts/provenance_audit.py --build --check` and the full repository audit.
- The provenance registry validates traceability and coverage only; it is not proof of ownership or legal clearance.
- If origin, permission, or licence is unknown, do not copy the material and explicitly record `Unknown / Unverified` or an absent licence.

## Проверки

    py scripts/build_catalog.py
    py scripts/build_catalog.py --check
    py scripts/search_catalog.py GitHub --kind skill
    py -m unittest discover -s tests -v
    py scripts/audit_repo.py --full
    py scripts/audit_repo.py --full --json
    py scripts/provenance_audit.py --check
    git diff --check

## Проверка обновлений и оценки

Для активных проектов рекомендуется ревизия раз в 90 дней, для быстро меняющихся — чаще. Дата last_checked не обновляется автоматически. Если критерии не проверены, оставляй rating пустым и tier unassessed.
