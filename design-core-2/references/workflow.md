# Project lifecycle

## Intake

Accept the requirement summary refined in ChatGPT or elsewhere. Determine purpose, users, screens, workflows, actions, data/states, language/direction, device needs and acceptance criteria; confirm the expected preview is public and what information is safe to publish. Ask only questions that materially affect scope or behavior. Do not build while consequential contradictions or missing decisions remain. Do not force production hosting or backend choices at this stage.

For a new project create a dedicated GitHub repo with fresh history (never reuse an unrelated repo). Use the user's authorized GitHub tools/CLI/browser as available; if none can create or write, prepare locally and ask for the specific access. Use public preview-only content; on GitHub Free a public repository may be needed for Pages, and its source is also public. If project requirements or source must stay private, clarify access/plan or exclude sensitive content before publishing. Never place secrets in history, even if later deleted.

## Project documentation

Keep REQUIREMENTS.md (approved scope, decisions, unresolved issues, project-specific color choices, acceptance criteria), STATUS.md (current phase, tested sketch version and commit, separate latest verified public version/URL and offline version/URL, explicit approval evidence, blockers), CHANGELOG.md (versions, changes, verification and approval records) short and current. Do not generate additional planning documents unless the user requests them or a project-specific need justifies it. Tests and source files are not project documentation.

Record in STATUS.md these machine-readable lines exactly (use "-" for unset values), followed by concise human notes:

```
phase: clean
sketch-version: -
sketch-commit: -
approved-version: -
approved-commit: -
approval-evidence: -
```

Phases: intake, clean, simulation, review, approved, production. Use clean only after requirements are clear; simulation only after clean checks pass; review after simulation checks and delivery pass; approved only after explicit user approval; production only after the gate. Set sketch-version and sketch-commit to the tested source tag/commit. Since recording a commit hash in a tracked file changes its enclosing commit, record the tested source commit in a subsequent docs-only commit, not as its own hash. The tag points to the tested source including applicable changelog and source changes; documentation commits recording publication/approval do not change the sketch version. On resume verify tag, commit and source diff. If deployment fails, keep the latest tested source version separate from the latest verified online and offline versions; do not replace their verified links until the matching artifacts pass. An unrelated docs-only commit is allowed; source modifications invalidate approval until the new sketch is reviewed.

## Clean sketch → simulation → review

Implement the clickable UI and navigation from clarified requirements without dummy records or simulated business outcomes. Empty/default states and form interaction must work; no real integrations. Check rendering, navigation and states. Save the clean checkpoint in Git. Then immediately add simulation in a separate commit on the same source. Do not request user approval in between. The first deliverable begins at project version 1.0.0 unless the user supplied another starting version; intermediate checkpoints remain in Git without falsely advertising a complete release. Follow simulation and delivery references.

During review, collect corrections, implement in the same source, and return to verification. Apply patch to small fixes (e.g. 1.0.0 → 1.0.1); minor to meaningful additive improvements (1.0.2 → 1.1.0); major only to fundamentally incompatible changes, not ordinary tweaks. Reset trailing numbers according to semantic versioning. Each completed independently verified change receives a version, regardless of user approval. If changes must land together, use the highest applicable increment. Do not version failed attempts. Preserve all versions with commits and tags; never overwrite them. Record approval separately.

## Explicit approval and production

Treat approval as specific to the current verified, delivered sketch. If the user says only "OK" in an unclear context, ask whether they explicitly approve version X for real implementation. Store a short accurate approval evidence excerpt (no private data on a public repo), approved-version and approved-commit matching the tested source. Verify the actual preview branch/tag with Git (not merely the document). From the skill directory run:
```sh
python3 scripts/release.py gate /path/to/project/STATUS.md --version 1.0.0 --commit ACTUAL_TESTED_COMMIT
```
Pass the actual checked tag commit, not a guessed value. Ensure approval was actually given and tag/source match; never fabricate approval evidence or set the fields on the user's behalf without the message. If later UI changes invalidate approval clear the approval fields and return to review.

After approval choose real hosting, backend/data/service architecture and permissions with the user; decide only consequential unresolved matters. Continue the approved React code, not a rewrite or native conversion. Keep the preview branch and public deployment separate from the production branch/build/host. If production code/data must be private while the prototype repo is public, do not push it there; resolve private hosting/repository visibility with the user before uploading production material. Remove simulation UI, mock adapters, fixtures and test-only runtime entrypoints from production builds; reuse the same components and interfaces with real adapters. Verify real behavior in a safe authorized test environment; no destructive/live calls merely to test. Use actual service credentials securely at deployment, never in frontend assets, public history or chat. Production publication requires the chosen destination and authorized access.
