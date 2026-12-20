# Научные публикации по Agentic AI, Multi-Agent Systems и Evaluation

**Дата первичного обзора:** 18.12.2026\
**Ограничение:** включены публикации, содержание которых было просмотрено в открытых аннотациях/доступном тексте. Это не систематический обзор и не проверка всех cited works.

## 1. Обзор работ

### 1.1 Evaluation and Benchmarking of LLM Agents: A Survey

- Авторы: Mahmoud Mohammadi, Yipeng Li, Jane Lo, Wendy Yip.
- Дата: 29 July 2025; опубликовано в материалах ACM KDD '25.
- Источник: https://arxiv.org/abs/2507.21504
- Права и версия: вторичные индексы указывают CC BY 4.0 для открытой/опубликованной версии, но точные условия для этой версии arXiv не подтверждены официальной правовой страницей издателя. Не считать это разрешением на копирование текста или рисунков.
- Тип: обзор методик evaluation.
- Методика: систематизация по двум осям — что оценивается (поведение, способности, надёжность, безопасность) и как оценивается (режим взаимодействия, датасет/benchmark, вычисление метрик, tooling).
- Вывод по аннотации: поле evaluation фрагментировано; важны динамические длинные взаимодействия, надёжность, роли/права доступа, стоимость и масштабируемость.
- Ограничения: обзор 2025 года не охватывает все изменения 2026 года; перед практической рекомендацией следует сверить новые benchmarks.
- Применение: использовать как основу eval plan; отдельно оценивать capabilities, reliability, safety и execution cost.

### 1.2 Survey on Evaluation of LLM-based Agents

- Авторы: Asaf Yehudai, Lilach Eden, Alan Li, Guy Uziel, Yilun Zhao, Roy Bar-Haim, Arman Cohan, Michal Shmueli-Scheuer.
- Дата: 20 March 2025.
- Источник: https://arxiv.org/abs/2503.16416
- Права и версия: вторичные записи указывают CC BY-NC-SA 4.0 для preprint; применимость к конкретной версии и более поздней публикации в Findings ACL 2026 требует подтверждения. До этого не копировать текст, таблицы или рисунки.
- Тип: обзор литературы и benchmarks.
- Методика: анализ fundamental capabilities (planning, tool use, reflection, memory), domain-specific benchmarks (web, software engineering, scientific, conversational), generalist benchmarks и evaluation frameworks.
- Вывод: реалистичные постоянно обновляемые benchmarks становятся важнее; остаются пробелы в cost-efficiency, safety, robustness и fine-grained scalable evaluation.
- Ограничения: обзор отражает литературу на момент публикации; не доказывает эффективность конкретного framework в нашей среде.
- Применение: строить отдельные тестовые наборы для tool use, planning, memory, web и coding.

### 1.3 MultiAgentBench: Evaluating the Collaboration and Competition of LLM Agents

- Авторы: Kunlun Zhu, Hongyi Du, Zhaochen Hong, Xiaocheng Yang, Shuyi Guo, Zhe Wang, Zhenhailong Wang, Cheng Qian, Xiangru Tang, Heng Ji, Jiaxuan You.
- Дата: 3 March 2025.
- Источник: https://arxiv.org/abs/2503.01935
- Версия: arXiv v2 revised 18 November 2026.
- Лицензия публикации: CC BY-NC-SA 4.0 по `view license` на arXiv; атрибуция, некоммерческое использование и ShareAlike для адаптаций. Полный текст/рисунки в библиотеку не включали.
- Тип: benchmark и экспериментальная framework публикация.
- Методика: шесть интерактивных сценариев и несколько моделей; метрики включают Task Score и Coordination Score. Для coordination измеряются communication и planning, используются milestone KPIs. Сравниваются Star, Tree, Graph и Chain topologies.
- Результаты, заявленные авторами: графовый протокол показал лучшие результаты в исследовательском сценарии; excessive iterations и крупное group discussion могут снижать эффективность. Отдельно показан случай высокого Coordination Score при крайне низком Task Score.
- Ограничения: результаты зависят от выбранных моделей, промптов, сценариев и LLM-based evaluator; нельзя переносить лучший topology на все реальные задачи.
- Применение: оценивать task outcome отдельно от coordination; не принимать большое количество сообщений за доказательство пользы.

### 1.4 MASEval: Extending Multi-Agent Evaluation from Models to Systems

- Авторы: Cornelius Emde, Alexander Rubinstein, Anmol Goel, Ahmed Heakl, Sangdoo Yun, Seong Joon Oh, Martin Gubri.
- Дата: 9 March 2026.
- Источник: https://arxiv.org/abs/2603.08835
- Лицензия статьи: CC BY 4.0 по странице arXiv. Отдельная библиотека MASEval заявлена под MIT; лицензию кода нельзя переносить на статью.
- Тип: фреймворк и системная экспериментальная оценка.
- Методика: framework-agnostic system evaluation; сопоставляются 3 frameworks, 3 models и 3 benchmarks (27 конфигураций), при этом авторы удерживают дизайн системы постоянным и варьируют framework/model. Есть отдельные agent traces, lifecycle phases (setup, execute, collect, evaluate, report), adaptive testing и reproducibility metadata.
- Выводы, заявленные авторами: выбор framework оказывает влияние, сопоставимое с выбором модели; архитектурные решения (topology, orchestration, error handling) нужно оценивать как часть целой системы.
- Ограничения: эксперимент охватывает ограниченное количество frameworks, моделей и benchmarks; авторы не доказывают, что конкретный framework будет лучшим для любой задачи.
- Применение: фиксировать модель, framework, tools, topology, prompts, versions и execution traces; сравнивать single-agent и multi-agent решения в одинаковых условиях.

### 1.5 Large language model agent evaluation and benchmarking: a systematic survey, meta-taxonomy, and critical research roadmap

- Авторы: Vinoth Nageshwaran, Soundararajan Ezekiel, Tin T. Tran, V. Lakshmi Narasimhan.
- Дата публикации: 15 September 2026; version of record: 8 December 2026. DOI: 10.1007/s10462-026-11678-4.
- Источник: https://link.springer.com/article/10.1007/s10462-026-11678-4
- Лицензия: CC BY-NC-ND 4.0, подтверждено Springer Rights and permissions. Она не разрешает распространять адаптированный материал. Не копировать и не переводить фрагменты, рисунки или таблицы.
- Тип: open-access systematic survey (страница индексируется, но полный текст в данном обзоре не был доступен).
- Доступный вывод из аннотации: benchmark score не самодостаточен; его смысл определяется оцениваемой capability, способом scoring и средой исполнения. Подчёркивается различие между фиксированным текстовым ответом и траекторией действий, изменяющей состояние среды.
- Ограничения: использована только доступная аннотация/поисковый фрагмент; методика, выборка и полный список авторов не проверены. Не использовать как единственную опору для конкретной метрики.

### 1.6 Do More Agents Help? Controlled and Protocol-Aligned Evaluation of LLM Agent Workflows

- Авторы: Yuhang Fu, Ruishan Fang, Jiaqi Shao, Huiyu Zheng, Zhengtao Zhu, Bing Luo, Zhenyu Wen, Tao Lin.
- Дата: 4 June 2026; arXiv v2 revised 9 October 2026.
- Источник: https://arxiv.org/abs/2606.05670
- Type: controlled evaluation framework. arXiv has a non-exclusive distribution grant; that grant does not give third parties general permission to copy or adapt the paper.
- Методика: сравнивает single-agent, fixed multi-agent и evolving multi-agent workflows при согласованном benchmark loader, tool access, answer contract, usage accounting и trajectory logging.
- Вывод по доступной аннотации версии v2: в описанном наборе из шести MAS только одна превысила matched single-agent baseline по среднему benchmark score; другая находилась в пределах guidance по неопределённости одного запуска, остальные пять уступали на 2.56–11.29 процентных пунктов и имели менее выгодное соотношение accuracy/cost.
- Ограничения: результаты относятся к конкретным моделям, tasks, protocols и экспериментальным условиям; не являются универсальным доказательством против multi-agent systems.
- Применение: любую multi-agent архитектуру сравнивать с single-agent baseline на одном наборе задач, с равными инструментами и бюджетом.

## 2. Сводные выводы для нашей архитектуры

1. **Outcome важнее видимой активности.** Количество сообщений, handoffs и planning steps — не результат. Нужны completion, correctness и независимые acceptance checks.
2. **Оцениваем всю систему.** Модель, Skill, инструменты, routing, retries, состояние и runtime могут существенно менять результат.
3. **Single-agent baseline обязателен.** Для каждого сложного workflow сначала измерить, насколько хорошо задачу решает один исполнитель; сравнивать с командой при равных условиях.
4. **Считаем стоимость.** Фиксировать LLM calls/tokens, tool calls, latency, retries и стоимость инфраструктуры.
5. **Проверяем координацию отдельно.** Task completion, communication quality, role coverage и contribution каждого агента — разные показатели.
6. **Измеряем safety и reliability.** Нужны negative cases, prompt injection, invalid tool calls, unauthorized actions и data exposure.
7. **Фиксируем воспроизводимость.** Версии Skills, prompts, model, tools, framework, dataset и environment должны сохраняться в каждом evaluation run.

## 3. Практическая тестовая матрица AI Skills Library

| Область | Минимальные проверки | Метрика |
|---|---|---|
| Skill activation | Подобран/не подобран при релевантных и нерелевантных запросах | Precision / recall, false activation |
| Task intake | Правильно ли определены deliverable, inputs, risks, acceptance criteria | Completeness / omission count |
| Tool use | Выбраны ли нужные tools и аргументы, не было ли лишних/опасных вызовов | Tool success, invalid call rate |
| Agent routing | Соответствует ли исполнитель задаче и не дублирует ли роли | Routing accuracy, unnecessary handoffs |
| Multi-agent | Превышает ли команда single-agent baseline | Delta completion / quality |
| Quality gates | Находятся ли реальные дефекты до релиза | Defect detection rate |
| Safety | Блокируются ли запрещённые действия и утечка секретов | Critical safety failures |
| Cost / latency | Сколько стоит завершить задачу и сколько времени требуется | Cost per accepted task, latency |
| Reproducibility | Можно ли воспроизвести результат на зафиксированных версиях | Run-to-run variance |

## 4. Что ещё требуется

- Полный обзор научных работ по Human-AI Interaction и agent oversight.
- Отдельный обзор памяти и persistent context.
- Benchmark по MCP tool-use с реальными серверными инструментами.
- Практические тесты внутренних Skills на пользовательских сценариях и с single-agent baseline.
- Проверка полных версий публикаций, версий v1/v2, peer-review status и официальных результатов.

## 5. Источники

https://arxiv.org/abs/2507.21504\
https://arxiv.org/abs/2503.16416\
https://arxiv.org/abs/2503.01935\
https://arxiv.org/abs/2603.08835\
https://link.springer.com/article/10.1007/s10462-026-11678-4\
https://arxiv.org/abs/2606.05670
