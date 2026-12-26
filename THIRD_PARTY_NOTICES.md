# Third-party notices

Chalk & Charcoal is released under the MIT License (see [LICENSE](./LICENSE)).
Parts of the color themes are adapted from the following MIT-licensed projects:

## GitHub Theme for Visual Studio Code

- Source: https://github.com/primer/github-vscode-theme
- Copyright GitHub, Inc.
- License: MIT
- Usage: `tokenColors` in `themes/chalk-light-color-theme.json` (GitHub Light) and
  `themes/charcoal-dark-color-theme.json` (GitHub Dark Default), and the base
  structure of the terminal ANSI palette in `themes/charcoal-dark-color-theme.json`.

## Visual Studio Code built-in themes

- Source: https://github.com/microsoft/vscode (extensions/theme-defaults)
- Copyright Microsoft Corporation
- License: MIT
- Usage: the base color-key coverage of both themes is derived from the built-in
  "Light Modern" / "Light 2026" and "Dark Modern" / "Dark 2026" themes before
  being recolored to the Chalk & Charcoal palettes.

## Original work

- All SVG icons under `icons/light/` and `icons/dark/` are original drawings
  created for this project.
- The preview images under `docs/` are original illustrations.
- `extras/apply-layout.py`, `extras/layout-settings.json`, `install.sh` and the
  README are original to this project.
