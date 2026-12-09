# Design Core 2.0

Independent Agent Skill for clickable React web prototypes using the official shadcn/ui preset, removable simulation, two verified preview formats and explicit approval before real implementation.

- Skill package: [design-core-2/SKILL.md](design-core-2/SKILL.md). Install the whole directory using the agent platform's documented skill installation method.
- Skill release: **2.0.0**. Project versions are independent.
- Requirements: a compatible skills-capable agent, Node/npm, Git, Python 3 for deterministic helpers, authorized GitHub access and a browser/test environment. The official shadcn/ui skill is obtained in each project.
- Regression checks: `python3 -m unittest discover -s evals -v` (stdlib only).
- Evaluation cases: [evals/cases.json](evals/cases.json); evidence and limitations: [evals/RESULTS.md](evals/RESULTS.md).

The skill itself does not include a prebuilt web app or require a particular local computer.

## Maintainer context
- [Approved design decisions (Hebrew)](docs/DECISIONS.md)
- [Development and maintenance guide (Hebrew)](docs/MAINTENANCE.md)
- [Skill changelog](CHANGELOG.md)

Only install the `design-core-2/` skill directory. The root documentation and evals are for maintenance.
