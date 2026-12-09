# Acceptance and evidence

Before every deliverable use actual tool output and source inspection; run the smallest sufficient rerun after corrections. Do not claim pass based on code intent alone.

| Gate | Required evidence |
|---|---|
| Requirements | Every approved feature maps to a screen/action/state or explicit exclusion; no unresolved consequential question before build. |
| Build | Reproducible dependency install using lockfile, TypeScript typecheck, lint if configured (configure a sensible linter for new projects), successful production-format Vite build. |
| Official UI | Verify components.json and preset config; inspect imports/diffs for nonofficial UI replacements, unrelated style changes and consistent variants. |
| Clean | Browser: all routes/screens load and navigation, dialogs/forms/controls respond; no dummy records, mock outcomes, real calls, runtime exceptions or failed assets. |
| Simulation | Execute coverage matrix for every relevant action/state; on/off transition, deterministic reset, touch/keyboard/mouse panel access, no real effects. Keep a repeatable browser test suite for regressions. |
| Layout/accessibility | Check representative narrow phone and desktop viewports (e.g. 360×800 and 1440×900), RTL where applicable, no viewport overflow or overlapping controls, readable labels, keyboard traversal/focus, dialog dismissal, contrast, touch targets and meaningful accessible names. Use screenshots and available accessibility checks; investigate serious findings. |
| Public delivery | Clean public source/history and bundles (inspect outgoing diff, generated assets and use available secret scan); successful Pages deploy, anonymous URL, matching version, no broken resources or real data. |
| Offline | Static HTML precheck; file:// with network blocked, matching version, navigation, representative actions, simulation toggle/reset. |
| Production | Explicit approval evidence matches actual tested tag; production build excludes simulation entry, fixtures and panel; real adapters tested against authorized safe services; separate production hosting. |

If a mandatory test cannot run due to environment limitations, record the exact unexecuted check and why. A partial preview may be shared clearly as unverified only if safe, but do not mark review-ready, solicit final approval, or begin production on that basis. Do not broaden permissions, perform real external side effects, or bypass a gate to make a test pass. Fix errors before release; if blocked preserve checkpoints, keep prior valid preview, ask for the missing capability when needed.

Report briefly: exact version and phase, changes, passed checks, unexecuted/failed checks and blockers, verified links. Record evidence in CHANGELOG.md or concise notes in STATUS.md; do not flood the user with logs. Maintain automated project regression tests for discovered defects.
