# Phase 2 — финансы и технические дисциплины

**Дата:** 18.12.2026\
**Статус:** созданы внутренние Skills и первичные методики; полноценный обзор законодательства, финансовых продуктов и специализированных инструментов ещё не выполнен.

## 1. Финансовое моделирование

Создан financial-modeling:
- бюджеты и cash flow по датам;
- графики задолженности и процентов;
- unit economics и break-even;
- conservative/base/optimistic scenarios;
- sensitivity analysis;
- независимая перепроверка формул.

Главный принцип: исходные факты, ожидания и сценарные допущения разделяются. Платежи, сделки и другие финансовые действия не выполняются.

## 2. Технические расчёты

Создан technical-calculation-check:
- исходные значения и единицы;
- sign convention и область определения;
- выбор формулы по методичке;
- аналитическое/символьное и численное решение;
- размерностный анализ;
- независимая проверка и граничные случаи;
- округление и корректная запись результатов.

## 3. Инструменты и источники для дальнейшего исследования

| Направление | Первичные источники | Что требуется проверить дальше |
|---|---|---|
| Excel и финансовые таблицы | https://support.microsoft.com/excel | формулы, финансовые функции, Power Query, Pivot, VBA, version/OS differences |
| Python workbook | https://openpyxl.readthedocs.io/ | форматирование, формулы, charts, named ranges, limitations recalculation |
| Символьная математика | https://docs.sympy.org/latest/index.html | equations, units, simplification, exact arithmetic, assumptions |
| Численные вычисления | https://numpy.org/doc/stable/ | arrays, linear algebra, numerical precision |
| Научные методы | https://docs.scipy.org/doc/scipy/ | optimization, integration, interpolation, statistics and signal processing |
| Личные финансы и налоги | Официальные налоговые/финансовые регуляторы выбранной страны | юрисдикция, дата действия правил, правовой статус источника |
| Инвестиции и торговля | Официальные regulator/market data sources и documentation выбранного инструмента | рыночные данные, backtest bias, fees, liquidity, risk and regional availability |

## 4. Пробелы

- Не проводился country-specific audit налогов и бухгалтерских правил для РФ/ЕС/других стран.
- Не проверены актуальные тарифы банков, брокеров и платежных сервисов.
- Не запускались Excel/LibreOffice stress tests на реальных книгах.
- Не выполнялся backtesting и не создавались торговые рекомендации.
- Не проверены MATLAB/Wolfram/TradingView и альтернативы.
- Не выполнялся экспертный safety review для расчётов, влияющих на реальное оборудование.

## 5. Применение в системе агентов

- Finance Analyst — financial-modeling + document-quality-check.
- Business Analyst — saas-validation + financial-modeling.
- Education Specialist — rubric-driven-education + technical-calculation-check.
- QA Reviewer — проверяет формулы, контрольные суммы и воспроизводимость.

## 6. Ограничения

Расчёт сам по себе не является профессиональным заключением. Персональные данные не должны помещаться в общую библиотеку. Любые инвестиционные или технические выводы требуют ясного указания допущений и ограничений.
