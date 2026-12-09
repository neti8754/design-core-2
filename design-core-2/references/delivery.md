# Preview delivery

## GitHub Pages

Use the project's own repository and a dedicated preview branch (e.g. preview). Publish only tested preview source. Keep production changes off that branch. On new repos configure Pages to use GitHub Actions through an authorized mechanism and build from the preview branch. Check current official GitHub Pages and Vite documentation and the repo's default branch and permissions; never assume access. Use [../assets/pages-preview.yml](../assets/pages-preview.yml) as a starting workflow; copy it to .github/workflows/pages-preview.yml only after matching the actual branch, lockfile package manager, verified Node version, build command and output directory. No production secrets. Use minimal Pages permissions and a single deployment concurrency group. Use a repository-relative Vite base or the documented base for the actual Pages URL; ensure nested route reload works (e.g. hash routes for static preview when needed). Do not alter host configuration unnecessarily.

Sources:
- https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site
- https://vite.dev/guide/static-deploy.html

Wait for the deployment result, then obtain the actual Pages URL from deployment/settings. Open it anonymously (no signed-in account required) and verify that the displayed version is the intended version; verify primary flows and static assets. Embed a small unobtrusive preview version marker via build-time version metadata to make verification measurable. Do not announce an inferred address or a pending deployment as successful. Retain the last verified version/link on deployment failure; diagnose build logs, fix/retest/redeploy without overwriting tags. If permissions or Actions are unavailable report the precise blocker and provide the local artifact; continue independent work.

## Same-version offline HTML

Generate a standalone HTML from the same React source and tested version, not a separate handmade prototype. Use a documented compatible build/inlining approach (e.g. a verified Vite single-file plugin with the same bundling options). Inline JS, CSS, fonts and image assets, avoid remote resources, workers or dynamic imports that require an HTTP server, and use compatible local navigation. Do not rewrite the UI from a rendered DOM. Use `python3 scripts/check_html.py /path/to/sketch.html` for a static precheck, then open the actual file with file:// in a browser while network is blocked; test representative navigation, simulation and reload. The precheck cannot replace the browser test. Always verify that both modes show the same version and behavior.

Provide the HTML as a hosted downloadable artifact (e.g. attach to the corresponding GitHub release or publish alongside the preview without including it in itself). Verify that it is accessible and complete. Use immediate local preview if the current environment provides it; offline file works independently of any personal machine or Codex. If the platform supports element annotations, use them for feedback, but do not require them.

## Each sketch response

End with version + verified latest public URL and offline HTML link when delivering. If a previously verified URL remains active but new deployment failed, label it as previous version. If a newer offline HTML passed its own checks, give it separately with its own exact version; no approval until both updated formats pass. If no link is verified, state the blocker; never make up one. For direct preview-only requests verify what is needed; do not perform unrelated edits.
