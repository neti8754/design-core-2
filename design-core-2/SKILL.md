---
name: design-core-2
description: "Build, revise, test, publish and approve interactive React web sketches using the fixed official shadcn/ui preset and a separate removable simulation mode, then implement the real web system only after explicit approval. Use for new web app/dashboard/CRM prototypes, UI sketch corrections, preview delivery, mock scenario testing, and approved sketch-to-production work using this workflow, including Hebrew requests such as בנה סקיצה, תקן את הממשק, נתוני דמה, or אישור סקיצה. Do not use for native/mobile apps, unrelated existing web projects, general design advice, or skill maintenance."
---

# Design Core 2.0

Manage the workflow, not the design system. Work on React web applications only. Keep one independent GitHub repository per project. Use the existing project repository when continuing work; never create a replacement for an unrelated correction.

## Mandatory boundaries

- Follow platform and user instructions first. For UI components, appearance and behavior, follow the official shadcn/ui skill and documentation; they take precedence over this skill's UI guidance. Design Core owns sequencing, approval, simulation separation, tests and delivery. If a conflict would break an approved requirement, stop that conflicting action and clarify.
- Use React, Vite, TypeScript, Tailwind CSS and official shadcn/ui base components exclusively. Use preset `b1VlIttI`. Compose screens from those components; do not introduce another component library, redesign components or substitute handcrafted lookalikes. Install and actually read the official shadcn skill before building or fixing UI. Read [references/ui.md](references/ui.md).
- Do not change the preset's visual settings unless the user explicitly requests a change to emphasis colors. Scope approved color modifications to the current project. Never change global defaults as a side effect.
- Keep the public sketch free of real customer data, credentials, production calls and secrets (including files in a public repository or its history). Do not publish the real system to the sketch address.
- Never connect real services or start production implementation until the user explicitly approves the exact tested sketch version. Silence, a request for another correction, or an ambiguous acknowledgment is not approval.
- Do not modify this skill in response to ordinary project feedback. Skill maintenance requires a separate explicit request.

## Choose the route

1. **New project:** read [references/workflow.md](references/workflow.md) and [references/ui.md](references/ui.md). Collect requirements before scaffolding. Resolve consequential conflicts, missing requirements and access questions with the user; use reasonable reversible defaults for routine implementation details.
2. **Resume or correct:** read the project's REQUIREMENTS.md, STATUS.md and CHANGELOG.md; inspect actual Git state and files. Resume the recorded phase. For sketch changes use the same React source, shadcn skill and original preset. Reopen only affected requirements; invalidate approval if the sketch changes. For color requests follow the UI reference before editing colors.
3. **Simulation:** after the clean clickable sketch is implemented and checked, automatically enter a distinct simulation phase without requesting approval. Read [references/simulation.md](references/simulation.md); reuse the clean sketch, never rebuild it.
4. **Deliver or revise sketch:** read [references/delivery.md](references/delivery.md) and [references/quality.md](references/quality.md). Verify and publish both viewing formats from the same version. Keep iterative feedback in the sketch phase; apply versioning per completed change.
5. **Approve or build real system:** read [references/workflow.md](references/workflow.md) and [references/quality.md](references/quality.md). Record explicit approval of the tested version and commit, then resolve the actual hosting/data/service choices. Continue from that React source, remove simulation from production and preserve the public sketch separately.

For a question without a request to build, answer it without scaffolding, publishing or changing code. If this skill is explicitly invoked for a non-Web target, explain its scope and do not convert the project. If a compatible implementation tool or permission is missing, continue independent work and report the exact blocker; do not fabricate a preview, test, skill installation or access.

## Project state and completion

Maintain only three concise project documents for requirements, state and changes (see workflow reference). Keep commit/tag versions independent of the skill version. Use `python3 scripts/release.py next CURRENT patch|minor|major` (path relative to this skill) to calculate the next version; use its `gate` command before production implementation to check the recorded approval against the actual sketch commit. A passing gate is not itself evidence of user approval.

For every completed sketch change, run relevant tests, update docs, commit, tag and publish; never increment a version for a question, unimplemented request, or an unsuccessful build. Do not overwrite prior tags or force-push. Approval is recorded separately, not treated as a UI change. If several corrections are applied and verified separately, version each; if inseparable, version the cohesive change once.

Finish every response during sketch work with the latest verified public preview link and version, including clarification or blocker responses if an existing preview exists. State whether the link is still the prior published version when an update fails. Provide the corresponding offline HTML link when delivering a version. If no verified preview exists, state why rather than inventing a URL. Prefer immediate local preview if available; do not require Codex or a running personal computer.

## Required quality loop

Implement → verify → fix failures → rerun affected checks → publish → verify the live version. Never present a broken or unverified build as ready or imply tests passed that were not run. Use the quality reference for acceptance criteria. Keep a concise status and report concrete remaining blockers. Ask the user for sketch approval only after both delivery forms and required checks pass.
