# ai-harness

Portable library of agent skills following the `agentskills.io` format.

## Skills

| Skill | Purpose |
| --- | --- |
| `algorithm-steering` | Pre-code scale check and post-draft review against naive O(N²)/full-scan code and over-heavy runtime deps. |
| `formal-spec` | Design, anti-cheat rules, and checker selection for Quint, TLA+, and Promela/Spin specs. |
| `grilling` | Interview the user in rounds to clarify raw, ambiguous, or high-stakes plans before building. |
| `find-skills` | Discover existing skills on `skills.sh` and GitHub without blind auto-install. |
| `skill-eval` | Necessity filter, read-only security audit, and paired A/B benchmarking for skills. |
| `deep-search` | Multi-channel search across 0-star repos, YouTube metadata/comments, domain catalogs, and closed sources. |
| `repo-bootstrap` | Stack selection, companion files, GitHub-first automation, and GitLab/Codeberg/Tangled mirrors for new projects. |
| `ui-guidelines` | Prevent layout shifts and UI regressions across Web, Flutter, mobile, and desktop interfaces. |
| `mc-mod-build` | Develop, build, test, and package Minecraft mods (1.21.1 & 26.3, Fabric & NeoForge). |
| `kidou` | Configure and run Minecraft servers and test stands with Kidou. |
| `mcns-cdn` | Publish and fetch artifacts via McnCDN (`cdn.mikchan.net`). |
| `coreprotect-logs` | Query live CoreProtect SQL databases strictly read-only with index guards against full-table scans. |

## Usage

Link skills globally without copying them into project repositories:

```powershell
npx skills add <path-to-ai-harness> -g
```

See `AGENTS.md` for authoring, security auditing, and A/B verification rules.

## Upstream Attributions & Design Rationale

- **`find-skills`**: adapted from [`vercel-labs/skills`](https://github.com/vercel-labs/skills/tree/main/skills/find-skills) (MIT License) — removed `-y` auto-install, added GitHub search fallback and `skill-eval` gating.
- **`grilling`**: adapted from [`mattpocock/skills`](https://github.com/mattpocock/skills/tree/main/skills/productivity/grilling) (MIT License) — tuned triggers to clarify raw or ambiguous designs while skipping concrete bugfixes.
- **`ui-guidelines`**: adapted from [`emilkowalski/skills`](https://github.com/emilkowalski/skills) (`fix-layout-shift`) and [`vercel-labs/agent-skills`](https://github.com/vercel-labs/agent-skills) (`web-design-guidelines`) (MIT License) — synthesized into a cross-platform (Web + Flutter/mobile/desktop) anti-shift guide.
- **`kidou`**: upstream skill distributed with Kidou (`kidou.skill`).
- **`mcns-cdn`**: upstream skill served by McnCDN (`https://cdn.mikchan.net/ai/SKILL.md`).
- **Design rationale:**
  - *Keep root `AGENTS.md` minimal:* Gloaguen et al., *Evaluating AGENTS.md* (`arXiv:2602.11988`) — bloated or auto-generated context files rarely improve task success and increase inference cost by >20%.
  - *A/B-gate every skill:* *SkillsBench* (`arXiv:2602.12670`) — generic methodology skills often yield zero or negative lift while inflating token usage.
  - *Flat single-level skill structure:* *Is Progressive Disclosure All You Need for Long-Context Agents?* (`arXiv:2607.17598`) — flat discovery outperforms nested routing trees.
  - *Pre-code + post-draft anti-naive pass (`algorithm-steering`):* *EffiBench* and *PIE* (Performance-Improving Edits) — LLMs default to naive algorithms under correctness-only prompts and improve significantly with explicit reflection passes.