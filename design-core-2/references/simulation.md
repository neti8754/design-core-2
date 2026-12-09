# Simulation phase

Start automatically after the clean clickable sketch passes its checks. Do not mix the implementation phases or rebuild the UI.

- Derive a coverage matrix from REQUIREMENTS.md: every screen, action, meaningful state and scenario. Include empty, populated, loading, error, success, validation, disabled and boundary states wherever applicable. Use realistic synthetic data only. Map each action/state to a simulation control or deterministic interaction path and a test.
- Isolate fixtures, scenario definitions, mock service adapters and panel under a distinct simulation module. Define typed interfaces shared by the real UI and mock adapters; keep actual UI components free of mock-specific business logic.
- Add a clearly labeled, floating, movable simulation panel, available on all relevant screens; use existing official shadcn components and supported interactions for the controls. Make it usable by touch, keyboard and mouse, bounded within the viewport and non-obstructive; provide a reachable collapsed/restore control.
- Simulation is ON by default in every fresh preview load. Provide an always-available toggle to turn it off/on; OFF removes dummy records and simulated outcomes and returns to the clean interactive empty/default UI, without making real calls. ON restores the synthetic state. Provide a reset to deterministic initial conditions and controls for each applicable scenario; use visible labeling such as נתוני דמה for Hebrew.
- All mock actions stay local; never contact a real service, upload real files, send messages, charge, or call production APIs. Mock any external effects visibly. Use in-memory state or safe preview-only storage scoped to the preview.
- Keep the same UI in both modes. Test switches in both directions, clean-mode isolation, all known action/state paths, panel movement and reset on phone/desktop.
- Build production with a separate entry/configuration that excludes the simulation module and its dependencies, not just a hidden toggle. Verify bundle output and browser behavior before release.
