# Third-Party Notices and Legal Attributions

All skills, manifests, tests, and scripts inside this repository are original,
clean-room syntheses written from scratch. No upstream source code or verbatim
`SKILL.md` files are copied or vendored.

Because this repository builds conceptually on publicly published talks,
research articles, open specifications, and open-source agent-skill projects,
their attributions, upstream URLs, and full license notices (for MIT and
Apache-2.0 works referenced) are preserved below.

## 1. Open Specifications and Tooling Standards

| Project | Author / Maintainer | License | Repository / Spec |
| :--- | :--- | :--- | :--- |
| Agent Skills Specification | Originally developed by Anthropic; maintained by Agentic AI Foundation (Linux Foundation) | Code: Apache-2.0; Docs: CC-BY-4.0 | https://github.com/agentskills/agentskills (https://agentskills.io/specification) |
| Agent Plugins Specification v1.1.0 | Agent Plugins Project | Open standard (see repo LICENSE) | https://github.com/agentplugins/agent-plugins-spec (https://agent-plugins.org/specification) |
| `vercel-labs/skills` (`npx skills`) | Vercel, Inc. | MIT | https://github.com/vercel-labs/skills |

## 2. Conceptual Inspiration: Open-Source Repositories

| Project | Copyright / Maintainer | License | Repository |
| :--- | :--- | :--- | :--- |
| `pstack` (`cursor/plugins/pstack` & `backnotprop/pstack`) | Copyright (c) 2026 Lauren Tan | MIT | https://github.com/cursor/plugins/tree/main/pstack and https://github.com/backnotprop/pstack |
| `ponytail` | Copyright (c) 2026 DietrichGebert | MIT | https://github.com/DietrichGebert/ponytail |
| `anti-slop` | Copyright (c) 2026 Miqdad Badjuber (antislop) | MIT | https://github.com/miqdadbadjuber/anti-slop |
| `emilkowalski/skills` | Copyright (c) 2026 Emil Kowalski | MIT | https://github.com/emilkowalski/skills |
| `graphify` | Copyright 2026 Safi Shamsi and the Graphify contributors | Apache-2.0 (pre-relicense portions MIT) | https://github.com/Graphify-Labs/graphify |
| `SkillSpector` (`skill-inspector`) | Copyright 2026 NVIDIA CORPORATION & AFFILIATES | Apache-2.0 | https://github.com/NVIDIA/SkillSpector |

## 3. Talks, Research, and Secondary Citations

- **Lauren Tan (`poteto`), SpaceXSI** - "All Code Is Slop (Except Mine)", AI Engineer Code Summit (published November 15, 2026): https://www.youtube.com/watch?v=O_zcc6Xl12g
  - Secondary post quoted in the talk: **Cindy Sridharan** (noting roughly 70% of daily agent tokens spent on verification).
- **Nate Herk** - "SpaceX Engineer Explains: The New Rules of Building With AI" (published December 5, 2026): https://www.youtube.com/watch?v=M7DZS0WnrGA
- **Anthropic Engineering** - "Effective harnesses for long-running agents" (November 26, 2025): https://www.anthropic.com/research/effective-harnesses-for-long-running-agents
- **Anthropic Engineering** - "Harness design for long-running application development" (March 24, 2026): https://www.anthropic.com/research/harness-design-long-running-apps

## 4. Unverified Local Workflow Concepts

- The concepts synthesized into `skills/test-gate/SKILL.md` and `skills/evidence-synthesis/SKILL.md` reflect clean-room generalizations of user-supplied local workflow skills (`test-audit` and `action-evidence-synthesis`). No public upstream repository or copyright holder could be independently verified for those two local files, and no verbatim text was copied. If an upstream author identifies origin and license terms, open an issue or pull request to add full attribution here immediately.

## 5. Reproduced MIT License Notices

```text
MIT License
Copyright (c) 2026 Lauren Tan (cursor/plugins/pstack, backnotprop/pstack)
Copyright (c) 2026 DietrichGebert (DietrichGebert/ponytail)
Copyright (c) 2026 Miqdad Badjuber (antislop) (miqdadbadjuber/anti-slop)
Copyright (c) 2026 Emil Kowalski (emilkowalski/skills)
Copyright (c) 2026 Vercel, Inc. (vercel-labs/skills)
Copyright (c) 2026 Safi Shamsi (Graphify-Labs/graphify legacy MIT portions)

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## 6. Apache License 2.0 Reference Notices

- `agentskills/agentskills` (code), `Graphify-Labs/graphify` (v8+), and `NVIDIA/SkillSpector` are licensed under the Apache License, Version 2.0 (http://www.apache.org/licenses/LICENSE-2.0).
- `Graphify` NOTICE summary: Copyright 2026 Safi Shamsi and the Graphify contributors. Pre-relicense MIT contributions remain available under MIT (`LICENSE-MIT` in the upstream repo).
- `SkillSpector` SPDX notice: Copyright 2026 NVIDIA CORPORATION & AFFILIATES.

## 7. Trademark and No-Endorsement Disclaimer

This repository is an independent open-source project. It is not affiliated with, sponsored by, or endorsed by SpaceXSI, Cursor, Anthropic, NVIDIA Corporation, Vercel Inc., Graphify Labs, Agentic AI Foundation, or any individual author named above. All product names, trademarks, and registered trademarks are the property of their respective owners.

## 8. Not Legal Advice

These notices follow standard open-source attribution hygiene for MIT and Apache-2.0 ecosystems. For commercial redistribution or corporate compliance questions, consult qualified legal counsel.
