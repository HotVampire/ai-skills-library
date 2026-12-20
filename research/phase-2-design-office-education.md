# Phase 2 — дизайн, Office и образование

**Дата:** 18.12.2026\
**Статус:** начальное исследование и внутренние процедуры созданы; внешние пакеты не установлены.

## 1. Дизайн

### Основной кандидат
Owl-Listener/designer-skills — MIT, 3 745 stars / 478 forks, pushed 2026-11-30 UTC. README различает domain Skills и Commands (workflow sequences) и описывает UX research, design systems, UX strategy, UI/interaction design, visual critique и design operations. Коллекция в основном ориентирована на Claude Code/Gemini CLI; переносимость в другие клиенты не гарантирована.

### Дополнительный source
OpenAI plugins содержит пример Figma plugin и правила design systems/Code to Canvas; это plugin packaging example, не доказательство универсальной доступности Figma MCP в текущем ChatGPT.

### Внутренний Skill
ui-ux-design-critique — самостоятельный процесс от user scenario и IA до визуальной критики, accessibility, responsive states и developer handoff.

### Пробелы
Figma/Canva/Photoshop/Illustrator/Blender workflow, 3D/motion, SVG/CSS animation, image generation, architecture visualization и asset licensing требуют отдельных проверок.

## 2. Office

### Кандидат
AlpaZZ/office-agent-skills — MIT, 1 star / 0 forks, pushed 2026-10-07 UTC. README заявляет skills для DOCX/PPTX/XLSX, LaTeX equations, Zotero fields и CrossRef/arXiv verification. Это тематически полезный кандидат, но с очень небольшим adoption signal; необходим аудит bundled dependencies, scripts и реальных выходных файлов в sandbox.

### OpenAI plugin examples
openai/plugins имеет examples для Google Slides и другие workflow. В plugin manifests может быть собственная лицензия; например, manifest openai-developers указывает Proprietary. Нельзя считать весь plugin bundle свободно копируемым.

### Внутренний Skill
document-quality-check проверяет DOCX/XLSX/PPTX по методичке и acceptance criteria. Отдельно проверяет вычисления, структуру, стили и визуальное открытие файла.

### Пробелы
Подробные Skills по python-docx, OpenPyXL, VBA, Power Query, LibreOffice, PDF rendering, ГОСТ и сложной диаграммной автоматизации требуют дальнейшего исследования и практических тестов.

## 3. Образование

Добавлен rubric-driven-education для работы по точному варианту и методичке. Он разделяет исходные данные, вычисляемые значения, допущения и неизвестные поля. Связанный document-quality-check обеспечивает форматирование, а qa-test-planning — независимую проверку.

Это внутренние процедуры, основанные на повторяющихся учебных задачах; они ещё не прошли полный набор evaluation datasets. Не создаются фиктивные измерения или источники.

## 4. Источники

- Designer Skills: https://github.com/Owl-Listener/designer-skills
- W3C WCAG 2.2: https://www.w3.org/TR/WCAG22/
- Material Design 3: https://m3.material.io/
- Office Agent Skills: https://github.com/AlpaZZ/office-agent-skills
- OpenAI plugin examples: https://github.com/openai/plugins
- Python-docx: https://python-docx.readthedocs.io/
- OpenPyXL: https://openpyxl.readthedocs.io/
- LibreOffice: https://www.libreoffice.org/discover/libreoffice/
