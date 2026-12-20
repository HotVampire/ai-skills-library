# Phase 2 — научные исследования и редактура текста

**Дата:** 18.12.2026\
**Статус:** предварительный научный обзор и внутренний Skill редакторской проверки созданы; систематический обзор литературы не завершён.

## 1. Научные исследования

Основные источники по evaluation и multi-agent workflows сведены в research/scientific-papers.md.

Наиболее важные практические выводы:
- нужно оценивать не только модель, но и всю систему: topology, framework, tool access, error handling и orchestration;
- single-agent baseline нужен перед оправданием дополнительных агентов;
- task completion отдельно от collaboration/coordination score;
- результаты и трассы должны фиксировать версию моделей, runtime, инструменты и параметры;
- safety, reliability, cost и latency — обязательные части оценки.

Это предварительный синтез. Не все перечисленные публикации прошли полный peer-review/status verification; исследования не доказывают универсальную оптимальность какой-либо архитектуры.

## 2. Human-AI interaction и oversight

В этой фазе не выполнен отдельный систематический поиск по HCI/oversight. Внутренние правила уже предусматривают:
- явно определённые approval gates;
- human review для публичных, финансовых, production и необратимых действий;
- трассируемые решения и источники;
- понятные статусы pass / fail / not_run;
- возможность остановить или скорректировать workflow.

Следующий шаг — сверить эти правила с научной литературой о trust calibration, automation bias, human control и explainability.

## 3. Редакторская компетенция

Создан editorial-quality-review для технических, учебных, деловых и разговорных текстов. Он ориентирован на:
- ясность и логичность;
- разнообразие синтаксиса без механического «очеловечивания»;
- терминологическую точность;
- соответствие аудитории и жанру;
- проверку фактов;
- сохранение авторского смысла.

Навык не предназначен для обхода AI-детекторов или маскировки авторства.

## 4. Ограничения

- Не проводился исчерпывающий search в ACM/IEEE/Google Scholar.
- Полный текст Springer paper по evaluation был недоступен в этом проходе; использованы доступные метаданные/аннотация.
- Для BenchAgent v1/v2 требуется закрепить exact version and citation before comparative use.
- Нужна отдельная литература по text style transfer, stylometry and human writing quality.
- Нужны практические evaluation runs на собственных Skills; пока их нет.

## 5. Источники

- https://arxiv.org/abs/2507.21504
- https://arxiv.org/abs/2503.16416
- https://arxiv.org/abs/2503.01935
- https://arxiv.org/abs/2603.08835
- https://link.springer.com/article/10.1007/s10462-026-11678-4
- https://arxiv.org/abs/2606.05670
