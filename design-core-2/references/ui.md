# UI contract

## Initialize and obtain official guidance

Verify Node, npm, Git and available skill installation mechanisms. Work from the project root. Use the official installer `npx skills add shadcn/ui` when missing, selecting the current agent/project scope without unnecessary global installation. Verify the installed skill by opening its actual SKILL.md (or platform-resolved equivalent); use it for every UI build and revision, even when already installed. If installation/access fails, retry via the platform-supported official mechanism; stop UI changes if the official skill cannot be obtained.

Approved initial command for a new empty project:
```sh
npx shadcn@latest init --preset b1VlIttI --template vite --rtl --pointer
```
Check current CLI help and official documentation before execution; if the CLI changed, use the documented equivalent preserving the exact preset, Vite, RTL and pointer behavior. Do not invent options or silently substitute another preset. Do not rerun initialization over an existing project to fix a component. Retain the scaffold lockfile, components.json and preset defaults; inspect the effective configuration and install only needed official components using the documented CLI. Keep the initialized configuration under Git. For Hebrew use lang="he", dir="rtl", and the official direction support; for other languages follow the project's requested direction, preserving RTL capability.

## Compose and correct

Use official component variants, documented composition and layout primitives. Ordinary semantic HTML, responsive CSS and project-specific composition/logic are permitted; another UI library or a custom replacement for an official base component is not. Preserve component accessibility, keyboard, focus, disabled and interaction behavior. Diagnose layout or usage before editing vendor component code; use the official skill for fixes and do not change the approved preset to solve a local layout issue. Use the preset typography, spacing, radius, icons, palette and states. Verify meaningful states on mobile and desktop.

## Explicit emphasis-color requests

1. When the user explicitly requests a color change, ask which accent colors and surfaces they want changed. Show visual samples (e.g. primary action, switch on-state, optional selected badge) with names/hex and ask for selection. If the user already chose exact colors and targets, confirm only unresolved choices.
2. Modify only approved emphasis tokens through shadcn's official CSS-variable theme mechanism: normally primary/primary-foreground, and related emphasis tokens only if needed for the requested surfaces. Keep readable foreground contrast; do not recolor semantic error/warning/success states, background, typography, radius, component shape or unrelated secondary elements. Do not globally override accent if it affects unrequested surfaces. Use documented variants where appropriate; if the desired scope cannot be achieved without changing unrelated surfaces or replacing a component, explain and ask before editing.
3. Verify light/dark states where supported, contrast, focus, switch states and badges where selected. Store the color choice in project REQUIREMENTS.md. Never apply it to other projects or the skill.

Official sources (consult current docs when needed):
- https://ui.shadcn.com/docs/skills
- https://ui.shadcn.com/docs/cli
- https://ui.shadcn.com/docs/theming
- https://ui.shadcn.com/docs/rtl/vite
- https://ui.shadcn.com/create
