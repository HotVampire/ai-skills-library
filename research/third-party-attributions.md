# Third-party materials and attribution register

**Checked:** 20.12.2026\
**Scope:** all tracked project files, Skill source links, research citations, dependency manifest, GitHub Actions references and available upstream licence files.

## 1. Directly included third-party material

**0 copied third-party source files identified in manual review.**

Manual review did not identify a complete third-party Skill, third-party script/package source, image, font, icon, diagram, or PDF embedded in the tracked tree. No copied external Skill directories were found. No licence notices from those external repositories therefore need to be reproduced for a known copied file at this time.

This is a bounded manual finding, not proof that no text similarity or small unmarked fragment exists. No plagiarism/similarity scan was run, and no pre-Git source provenance was available.

## 2. Runtime and CI dependencies (not vendored)

| Material | Author / copyright statement on upstream | Licence | What this repository does | Attribution consequence |
|---|---|---|---|---|
| PyYAML 6.0.5 | Ingy döt Net (2017–2021); Kirill Simonov (2006–2016) | MIT | Declares `PyYAML>=6.0,<7.0`; imports library at runtime; does not include its source | No source-code notice is being redistributed by this repository; preserve MIT notice if distributing upstream package copies |
| actions/checkout | GitHub, Inc. and contributors (2018) | MIT | Referenced in workflow using full commit SHA | No action source is bundled; attribution applies if action source is redistributed |
| actions/setup-python | GitHub, Inc. and contributors (2018) | MIT | Referenced in workflow using full commit SHA | No action source is bundled; attribution applies if action source is redistributed |

Evidence: [PyYAML upstream LICENSE](https://github.com/yaml/pyyaml/blob/main/LICENSE), [PyPI PyYAML 6.0.5](https://pypi.org/project/PyYAML/), [checkout LICENSE](https://github.com/actions/checkout/blob/main/LICENSE), [setup-python LICENSE](https://github.com/actions/setup-python/blob/main/LICENSE). The project requirement is a version range, not a lockfile; the local audit environment had PyYAML 6.0.5.

## 3. Referenced projects and documentation

| Source | Upstream author / holder | Upstream licence evidence | Use in this repository |
|---|---|---|---|
| Agent Skills specification / [agentskills/agentskills](https://github.com/agentskills/agentskills) | Project governance and maintainers; each contributor retains their own copyright under the governance model | Apache-2.0 for code/specification; CC BY 4.0 for documentation | Format/schema reference; no full Skill copied |
| [MicrosoftDocs/Agent-Skills](https://github.com/MicrosoftDocs/Agent-Skills) | Microsoft Corporation | CC BY 4.0 for docs; separate MIT `LICENSE-CODE` | Discovery/documentation reference; no Skill copied |
| [Owl-Listener/designer-skills](https://github.com/Owl-Listener/designer-skills) | MC Dean (repository LICENSE) | MIT | Discovery/evidence reference in UI/UX Skill; metadata says no source text copied |
| [AlpaZZ/office-agent-skills](https://github.com/AlpaZZ/office-agent-skills) | AlpaZZ (repository LICENSE) | MIT | Candidate only in landscape review; not copied |
| [github/awesome-copilot](https://github.com/github/awesome-copilot) | GitHub, Inc. | MIT | Collection discovery only; no content copied |
| [microsoft/skills](https://github.com/microsoft/skills) | Microsoft Corporation | MIT | Collection/discovery reference only; no content copied |
| [anthropics/skills](https://github.com/anthropics/skills) | Anthropic, PBC for inspected examples | Mixed/per-directory: the inspected `skills/internal-comms/LICENSE.txt` carries Apache-2.0; no root-wide licence was confirmed | Readme/collection discovery only; no Skill copied; cannot generalise one folder licence to all paths |
| [modelcontextprotocol/registry](https://github.com/modelcontextprotocol/registry) | Model Context Protocol project contributors | Transitional: new code/specification Apache-2.0; docs except specifications CC BY 4.0; legacy contributions without relicensing consent remain MIT | Reference source only; no server or registry source copied |
| [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers) | Model Context Protocol project contributors | Same transitional licensing statement in the repository | Reference source only; no server implementation copied |
| [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | Vercel Labs / contributors | No root LICENSE verified in the checked repository view | Reference link only; do not copy until the individual file's terms are verified |
| [openai/skills](https://github.com/openai/skills) | OpenAI / contributors | No root LICENSE verified in the checked repository view | Marked deprecated in its own README; reference only |
| [openai/plugins](https://github.com/openai/plugins) | OpenAI / individual plugin authors | No universal root licence verified; individual plugin manifests may specify Proprietary | Packaging/format reference only; no plugin files copied |

For every source above, an upstream licence applies to that upstream project's material, not to this repository's independently written notes or Skills. Merely describing functionality, linking to documentation, or using a public specification's field names does not transfer the upstream copyright to the link author. Conversely, public visibility is not permission to copy expressive content.

## 4. Scientific works referenced

| Work | Authors | Source / version | Licence evidence and limitation |
|---|---|---|---|
| *Evaluation and Benchmarking of LLM Agents: A Survey* | Mahmoud Mohammadi, Yipeng Li, Jane Lo, Wendy Yip | [arXiv:2507.21504](https://arxiv.org/abs/2507.21504); DOI 10.1145/3711896.3736570 | Secondary scholarly indexes report CC BY 4.0 for the published/open version; the exact rights page for the specific arXiv version was not independently established in this audit. Do not redistribute paper text/figures on this evidence alone. |
| *Survey on Evaluation of LLM-based Agents* | Asaf Yehudai, Lilach Eden, Alan Li, Guy Uziel, Yilun Zhao, Roy Bar-Haim, Arman Cohan, Michal Shmueli-Scheuer | [arXiv:2503.16416](https://arxiv.org/abs/2503.16416); later related publication in Findings ACL 2026 | Secondary records indicate CC BY-NC-SA 4.0 for the preprint, but the exact article/version rights statement was not confirmed from the primary legal code in this review. Treat broad reuse as unverified. |
| *MultiAgentBench* | Kunlun Zhu, Hongyi Du, Zhaochen Hong, Xiaocheng Yang, Shuyi Guo, Zhe Wang, Zhenhailong Wang, Cheng Qian, Xiangru Tang, Heng Ji, Jiaxuan You | [arXiv:2503.01935 v2](https://arxiv.org/abs/2503.01935), revised 18.11.2026 | arXiv record links CC BY-NC-SA 4.0. Attribution, non-commercial and ShareAlike conditions apply to adaptations. |
| *MASEval* | Cornelius Emde, Alexander Rubinstein, Anmol Goel, Ahmed Heakl, Sangdoo Yun, Seong Joon Oh, Martin Gubri | [arXiv:2603.08835](https://arxiv.org/abs/2603.08835) | Paper: CC BY 4.0. Separate MASEval software repository: MIT. Do not transfer the software licence to the paper. |
| *Large language model agent evaluation and benchmarking...* | Vinoth Nageshwaran, Soundararajan Ezekiel, Tin T. Tran, V. Lakshmi Narasimhan | [Springer DOI 10.1007/s10462-026-11678-4](https://link.springer.com/article/10.1007/s10462-026-11678-4), version of record 08.12.2026 | Publisher confirms CC BY-NC-ND 4.0. No distribution of adapted material derived from the article under that licence. |
| *Do More Agents Help?* | Yuhang Fu, Ruishan Fang, Jiaqi Shao, Huiyu Zheng, Zhengtao Zhu, Bing Luo, Zhenyu Wen, Tao Lin | [arXiv:2606.05670 v2](https://arxiv.org/abs/2606.05670), revised 09.10.2026 | arXiv selected non-exclusive distribution licence only; that licence gives arXiv permission to distribute and does not itself grant general public reuse/derivative rights. |

The current research file describes and cites these papers; it does not embed papers, figures, tables, or code. Academic citation is included as attribution, but it is not treated as a licence grant.

## 5. Attribution checklist if material is copied in a future change

Before adding a third-party text, Skill, script, image, font or data file:
1. Identify the exact upstream file and immutable commit/version.
2. Read the actual LICENSE and relevant NOTICE/file headers; do not rely only on repository badges.
3. Confirm the licence applies to that exact directory/file and author has authority to grant it.
4. Preserve copyright and licence notices; include NOTICE where required.
5. Mark modifications where required (for example Apache-2.0 and CC BY 4.0).
6. Check commercial-use, ND, SA and copyleft conditions.
7. Add a registry record with author, rightsholder, original URL, licence URL, changes and date.
8. Keep third-party material excluded from any blanket project licence unless its rights permit the combination.

## 6. Evidence limitation

No legal permission is inferred from a link or from a source's licence where no upstream source material was actually included. Licence findings above are attached to their upstream works only. For disputed authorship, derivative-work analysis, or cross-border reuse, obtain advice from qualified counsel.
