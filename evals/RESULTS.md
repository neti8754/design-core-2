# Design Core 2.0 — validation evidence

## Actual checks

- Official skill-creator quick_validate: PASS.
- Agent Skills name, description, relative links and size: PASS (39 lines, 2 frontmatter keys).
- Regression suite: 35/35 Python unittest cases passed; tested twice, including release-copy verification. Covers semver increments, fail-closed recorded approval checks, resource references in standalone HTML, package structure and Pages branch separation.
- Independent agent forward dry runs: 7 decision scenarios passed: ambiguous approval + color request, native app out of scope, Pages failure, incomplete intake, complex CRM, missing official dependency, explicit production approval.
- Baseline comparison: three of these scenarios run without loading the skill. Baseline handled broad safety and versioning; skill-guided answers additionally specified official theme tokens, visual choices, matching commit approval, offline delivery, simulation isolation and precise scope. This is a qualitative comparison of simulated decisions, not statistical evidence.
- Iteration: first forward run identified potential confusion between latest tested source and last successfully published versions. Updated workflow and delivery references to track online/offline versions independently and return exact version labels after failure. Subsequent checks passed.

## Not yet executed

- Full fresh React scaffold, actual shadcn CLI installation and real browser interaction; dependency/network access is environment-specific.
- Real GitHub Pages preview deployment and offline React build; no project was requested in this release.
- Automated skill-discovery accuracy across platforms, repeated quantitative token usage and model quality benchmarks. Explicit execution was tested by independent agents; implicit routing is specified, but was not measured with a live skill-discovery harness.

The remaining cases in cases.json are a maintained eval corpus, not claims of passed executions. A future end-to-end project pilot should execute them against real generated artifacts and report pass/fail for each gate.

## Sources
- https://agentskills.io/specification
- https://developers.openai.com/blog/eval-skills
- https://developers.openai.com/codex/skills
- https://ui.shadcn.com/docs/skills
- https://ui.shadcn.com/docs/theming
- https://ui.shadcn.com/docs/cli
- https://ui.shadcn.com/docs/rtl/vite
- https://vite.dev/guide/static-deploy.html
- https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site
