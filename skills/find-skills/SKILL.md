---
name: find-skills
description: "Search for existing agent skills when the user asks how to do a recurring workflow, wants a new capability, or asks to find a skill. Search skills.sh and GitHub, filter out generic fluff, and never install blindly without vetting."
---

# Find Skills

Use this skill to discover existing skills before writing one from scratch. Never install a found skill permanently without auditing and testing it first (`skill-eval`).

## 1. Search

Formulate specific multi-word queries (`"cloudflare workers"` rather than `"cloud"`):
1. Search the skills registry:
   ```bash
   npx skills find "<query>"
   ```
2. If registry results are thin or missing niche tools, search GitHub directly:
   ```bash
   gh search code "SKILL.md <keywords>" --limit 15
   gh search repos "<keywords> skill" --sort updated --limit 15
   ```

## 2. Quick Triage Before Downloading

Skip results that are just generic programming textbooks (TDD, Clean Code, basic git) or duplicate tools the agent already handles reliably. Prefer skills with focused scripts, concrete tool contracts, or verified pitfalls.

## 3. Stage & Hand Off to `skill-eval`

- Do **not** run `npx skills add ... -g -y` directly into the live environment.
- Inspect the skill files first (on GitHub or cloned into a temporary scratch folder), or test one-off with `npx skills use <source>@<skill>` only after a read-only safety check.
- Pass every promising candidate through the `skill-eval` skill (4-criteria gate, security audit, and paired A/B check) before adding it to `skills/`.

If nothing suitable is found, report that clearly instead of installing a noisy skill.