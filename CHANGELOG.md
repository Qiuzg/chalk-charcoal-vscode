# Changelog

## 1.0.0 — 2026-12-26

Initial release.

- **Chalk Light** color theme: flat pure-white surfaces (`#FFFFFF`), no borders, grayscale UI text (`#444D57` / `#6A737E` / `#959DA5`), purple accent (`#8454D4`), GitHub Light syntax colors. 772 UI color keys.
- **Charcoal Dark** color theme: flat near-black surfaces (`#101114`), lifted popups (`#17191D`), lighter purple accent (`#A685F5`), GitHub Dark Default syntax colors and terminal ANSI palette. 772 UI color keys.
- **Chalk Icons** file icon theme: 54 original 16×16 line icons in light and dark colorways (108 SVGs). The icon theme switches colorways automatically through VS Code's `light` icon-theme overrides whenever a light or dark color theme is active.
- **Minimal layout preset** (`extras/layout-settings.json` + `extras/apply-layout.py`): turns off the floating-card Modern UI, command center, layout controls, empty-editor watermark, tree indent guides and explorer Git decorations; keeps a vertical compact activity bar (16px icons); optional macOS font smoothing (`workbench.fontAliasing: antialiased`) and `window.zoomLevel: -0.5` for lighter, slightly smaller UI text.
- VSIX package and preview images (`docs/preview-light.png`, `docs/preview-dark.png`).
- Published to the VS Code Marketplace (`Qiuzg.chalk-charcoal`) via GitHub Actions Trusted Publishing (OIDC) — see `.github/workflows/publish.yml`.
