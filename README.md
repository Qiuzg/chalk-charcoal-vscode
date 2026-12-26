# Chalk & Charcoal

**Flat, paper-clean light and near-black dark themes for Visual Studio Code — with adaptive line icons and an optional minimal layout preset.**

[![VS Code Marketplace](https://img.shields.io/visual-studio-marketplace/v/Qiuzg.chalk-charcoal?label=marketplace&color=8454D4)](https://marketplace.visualstudio.com/items?itemName=Qiuzg.chalk-charcoal)
[![Installs](https://img.shields.io/visual-studio-marketplace/i/Qiuzg.chalk-charcoal)](https://marketplace.visualstudio.com/items?itemName=Qiuzg.chalk-charcoal)
[![License: MIT](https://img.shields.io/badge/license-MIT-8454D4.svg)](./LICENSE)

![Chalk Light preview](./docs/preview-light.png)

![Charcoal Dark preview](./docs/preview-dark.png)

<sub>Illustrative previews rendered with the themes' actual palette and icon files. Actual VS Code rendering may differ slightly.</sub>

---

## English

### What's inside

| Piece | Description |
| --- | --- |
| **Chalk Light** | Pure-white flat light theme: every surface `#FFFFFF`, no borders, grayscale text (`#444D57`, `#6A737E`, `#959DA5`), purple accent `#8454D4`, GitHub Light syntax colors. |
| **Charcoal Dark** | Near-black flat dark theme: every surface `#101114`, lifted popups `#17191D`, lighter purple accent `#A685F5`, GitHub Dark Default syntax colors and terminal ANSI palette. |
| **Chalk Icons** | 54 original 16×16 line icons in two colorways (108 SVGs). Switches between light and dark colors **automatically** with the active color theme. |
| **Extras (optional)** | Minimal layout preset + `apply-layout.py` + macOS font-tuning settings. |

### Highlights

- **Borderless, one flat surface.** Side bar, activity bar, title bar, tab bar, panel, terminal and status bar all share the same background as the editor. Only a hairline separates the panel from the editor.
- **Calm status bar.** No bright blue remote badge — it becomes plain secondary-colored text.
- **772 UI color keys per theme.** Starts from VS Code's built-in Light 2026 / Dark 2026 key sets and covers the full union of built-in themes (debug, testing, merge editor, notebooks, minimap, inlay hints, symbol icons, chat/agents panel, Modern UI colors, …), so less falls back to default blue/gray.
- **Full syntax palettes.** GitHub Light for Chalk Light; GitHub Dark Default for Charcoal Dark (plus its terminal ANSI 16-color palette).
- **Adaptive icons.** Icons use VS Code's icon-theme `light` overrides: choose **Chalk Icons** once, then switch `Chalk Light` ↔ `Charcoal Dark` and the icon colors follow.
- **Optional minimal chrome & lighter text.** Disable the floating-card Modern UI, hide the command center / layout buttons / big empty-editor logo, keep a compact vertical activity bar (16px icons instead of 24px), make macOS text render lighter (`workbench.fontAliasing: antialiased`) and slightly smaller (`window.zoomLevel: -0.5`).

### Install

**From the VS Code Marketplace (recommended)**

- In VS Code: open the **Extensions** view (`Cmd/Ctrl+Shift+X`), search for **Chalk & Charcoal**, and click **Install**
- Or run: `code --install-extension Qiuzg.chalk-charcoal`
- Or open: https://marketplace.visualstudio.com/items?itemName=Qiuzg.chalk-charcoal

**From GitHub Releases (manual VSIX)**

Download `chalk-charcoal-1.0.0.vsix` from the [Releases](../../releases) page, then either:

```bash
code --install-extension chalk-charcoal-1.0.0.vsix
```

or in VS Code: **Extensions** view → `…` → **Install from VSIX…**.

**Pick the themes**

- Color theme: `Cmd+K Cmd+T` (macOS) / `Ctrl+K Ctrl+T` → **Chalk Light** or **Charcoal Dark**
- File icon theme: Command Palette → **Preferences: File Icon Theme** → **Chalk Icons**

**Apply the minimal layout & font settings (optional)**

```bash
python3 extras/apply-layout.py               # layout preset + Chalk Light
python3 extras/apply-layout.py --theme dark  # layout preset + Charcoal Dark
python3 extras/apply-layout.py --theme light
python3 extras/apply-layout.py --revert      # restore the settings.json saved before the first apply
```

The script saves `settings.json.bak-chalk-original` on first run (used by `--revert`), creates a timestamped backup on every run, merges [`extras/layout-settings.json`](./extras/layout-settings.json), and removes the two legacy blue current-line overrides from `workbench.colorCustomizations` so they don't fight the theme.

> `apply-layout.py` supports macOS, Linux and Windows settings paths, or pass `--settings /path/to/settings.json` yourself.

### Layout & font settings explained

| Setting | Value | Effect |
| --- | --- | --- |
| `workbench.colorTheme` | `Chalk Light` / `Charcoal Dark` | Active color theme |
| `workbench.iconTheme` | `chalk-icons` | Chalk Icons (adapts to light/dark automatically) |
| `workbench.experimental.modernUI` | `false` | Turns off VS Code 2026's floating-card layout, gaps, rounded cards and extra borders → one flat surface |
| `workbench.shadows` | `false` | No shadows around side bar / panel |
| `window.commandCenter` | `false` | Hides the command/title box in the title bar |
| `workbench.layoutControl.enabled` | `false` | Hides the top-right layout buttons |
| `workbench.activityBar.location` | `default` | Keeps the activity bar vertical on the left (Explorer, Search, Source Control, Extensions…) |
| `workbench.activityBar.compact` | `true` | Compact activity bar: 16px icons (native 24px), 36px bar (native 48px), 28px item height (native 48px) |
| `workbench.fontAliasing` | `antialiased` | macOS only: grayscale font smoothing instead of subpixel — makes UI text look **lighter/thinner** overall |
| `window.zoomLevel` | `-0.5` | Scales the UI to ~91% (13px → ~11.9px). Remove this line or use `-0.25` if it feels too small |
| `workbench.tips.enabled` | `false` | No big logo / shortcut watermark in an empty editor |
| `workbench.startupEditor` | `none` | Don't auto-open the Welcome page |
| `workbench.tree.renderIndentGuides` | `none` | No vertical indent guides in the file tree |
| `workbench.secondarySideBar.defaultVisibility` | `hidden` | Don't pop open the secondary side bar in new workspaces |
| `workbench.view.alwaysShowHeaderActions` | `false` | Side-bar header actions appear only on hover |
| `explorer.decorations.colors` / `.badges` | `false` | No Git colors or M/U badges on file names in the Explorer (the Source Control view is unaffected) |

Everything in this table is optional — delete any line you don't want. `workbench.fontAliasing` only applies on macOS; it's harmless elsewhere.

> **Why does text look bolder than expected?** VS Code offers no UI font-weight setting, but on macOS `workbench.fontAliasing: "antialiased"` switches from subpixel to grayscale smoothing (lighter overall), and `window.zoomLevel: -0.5` brings the 13px default UI down to the ~12px range typical of compact native editors. Together they noticeably reduce the "bold" look.

### Palette

| Role | Chalk Light | Charcoal Dark |
| --- | --- | --- |
| Background (all surfaces) | `#FFFFFF` | `#101114` |
| Menus / hover widgets / command palette | `#FFFFFF` | `#17191D` |
| Primary text / code text | `#444D57` / `#24292E` | `#DFE1E5` / `#E6EDF3` |
| Secondary text & icons / dim / faint | `#6A737E` / `#959DA5` / `#B8BEC4` | `#8C9098` / `#757B86` / `#5F636B` |
| Hairline / border | `#EDEDED` / `#DADCDF` | `#22252A` / `#2B2F37` |
| Hover / pressed | `#F4F4F4` / `#EDEDED` | `#1A1C21` / `#23262D` |
| Accent (focus, links, cursor, active panel underline) | `#8454D4` | `#A685F5` |
| Filled buttons / badges | `#8454D4`, white text | `#8454D4`, white text |
| List selection / editor selection | `#F2EEFC` / `#8454D440` | `#8454D42E` / `#A685F540` |
| Current line | `#F6F6F6` | `#FFFFFF0A` |
| Git added / modified / deleted / conflict | `#28A745` / `#005CC5` / `#D73A49` / `#E36209` | `#3FB950` / `#58A6FF` / `#FF7B72` / `#FFA657` |
| Syntax: keyword / string / number-builtin / function / type-variable / comment / tag | `#D73A49` / `#032F62` / `#005CC5` / `#6F42C1` / `#E36209` / `#6A737D` / `#22863A` | `#FF7B72` / `#A5D6FF` / `#79C0FF` / `#D2A8FF` / `#FFA657` / `#9198A1` / `#7EE787` |

### Chalk Icons

- **Root folder:** purple rounded tile with a white folder (light: `#8454D4`, dark: `#8A63E0`).
- **Folders:** gray outline folder; `.git` in red; `node_modules`, `.venv`, `__pycache__`, `dist`, `build`, … in a dimmer tone.
- **Files:** `.gitignore`/`.gitattributes` → branch icon; `.python-version`, `tsconfig.json`, config files → gear; `pyproject.toml`, `Cargo.toml`, `package.json` → cube; `README.md`/Markdown → circled `i`; lock files → padlock; plus Python, JS/TS, React, Vue, Go, Rust, Java, C/C++ (chip), C#, Ruby, PHP, Swift, Kotlin, Lua, Zig, Shell, JSON, YAML, HTML/CSS, SQL, CSV/tables, Notebook, LaTeX, PDF, images, audio/video, archives, fonts, binaries, diff…
- All mappings live in [`icons/icon-theme.json`](./icons/icon-theme.json) — easy to tweak. Icons are original drawings; see [`icons/light`](./icons/light) and [`icons/dark`](./icons/dark).

### Repository layout

```
.
├── package.json                    # VS Code extension manifest (themes + icon theme)
├── themes/
│   ├── chalk-light-color-theme.json
│   └── charcoal-dark-color-theme.json
├── icons/
│   ├── icon-theme.json             # default = dark colorway, "light" section = light colorway
│   ├── light/*.svg                 # 54 icons for light color themes
│   └── dark/*.svg                  # 54 icons for dark color themes
├── docs/
│   ├── preview-light.png
│   └── preview-dark.png
├── extras/
│   ├── layout-settings.json        # optional minimal layout + font settings
│   └── apply-layout.py             # merge / switch theme / revert (with backups)
├── install.sh                      # install VSIX + apply layout
├── CHANGELOG.md
├── LICENSE
└── README.md
```

### Build from source

```bash
git clone https://github.com/Qiuzg/chalk-charcoal-vscode.git
cd chalk-charcoal-vscode
npx @vscode/vsce package          # produces chalk-charcoal-1.0.0.vsix
code --install-extension chalk-charcoal-1.0.0.vsix
```

### Credits & license

[MIT](./LICENSE) © 2026 Qiuzg — see also [THIRD_PARTY_NOTICES.md](./THIRD_PARTY_NOTICES.md).

- Syntax `tokenColors` adapted from [GitHub Theme for VS Code](https://github.com/primer/github-vscode-theme) (Light / Dark Default), MIT.
- Base color key coverage derived from VS Code's built-in Light Modern / Light 2026 / Dark Modern / Dark 2026 themes, MIT.
- Icons and preview images are original to this project.

---

## 中文说明

**Chalk & Charcoal** 是一套扁平极简的 VS Code 主题：纯白浅色 **Chalk Light**、近黑暗色 **Charcoal Dark**，外加会随明暗自动切换的原创线性彩色图标 **Chalk Icons**，以及可选的极简布局 / 细字体预设。

![Chalk Light 效果示意图](./docs/preview-light.png)
![Charcoal Dark 效果示意图](./docs/preview-dark.png)

<sub>示意图使用主题真实色值与真实图标文件绘制，实际渲染以 VS Code 为准。</sub>

### 内容

- **Chalk Light 颜色主题**：所有界面底色 `#FFFFFF`、无边框、灰阶文字（`#444D57` / `#6A737E` / `#959DA5`）、紫色强调色 `#8454D4`，GitHub Light 语法高亮。
- **Charcoal Dark 颜色主题**：所有界面底色 `#101114`（中性近黑），弹窗/菜单略亮为 `#17191D`，浅一档紫色强调色 `#A685F5`，GitHub Dark Default 语法高亮与终端 ANSI 16 色。
- **Chalk Icons 图标主题**：54 个原创 16×16 线性图标，浅色 / 深色各一套（共 108 个 SVG）。通过 VS Code 图标主题的 `light` 覆盖段自动跟随当前颜色主题的明暗——**只需选择一次图标主题，之后切换 Chalk Light / Charcoal Dark 图标颜色会自动变**。
- 两套颜色主题各覆盖 **772 个颜色键**（与 VS Code 内建主题全集对齐），调试、测试、合并编辑器、Notebook、Minimap、Inlay Hints、大纲/符号图标、聊天/Agents 面板、Modern UI 都已配色。
- 状态栏同样去掉蓝色 SSH 徽章（改为底色 + 次级灰色文字）；面板与编辑器之间仅保留一条发丝线。

### 安装

**方式一：VS Code Marketplace（推荐）**

- 在 VS Code 打开扩展面板（`Cmd/Ctrl+Shift+X`），搜索 **Chalk & Charcoal** 点击安装
- 或命令行：`code --install-extension Qiuzg.chalk-charcoal`
- 或打开：https://marketplace.visualstudio.com/items?itemName=Qiuzg.chalk-charcoal

**方式二：从 GitHub Releases 手动安装 VSIX**

1. 从 [Releases](../../releases) 下载 `chalk-charcoal-1.0.0.vsix`，然后：
   ```bash
   code --install-extension chalk-charcoal-1.0.0.vsix
   ```
   或在 VS Code 扩展面板右上角 `…` → **Install from VSIX…** 选择该文件。
2. 按 `Cmd+K Cmd+T`（Windows/Linux：`Ctrl+K Ctrl+T`）选择 **Chalk Light** 或 **Charcoal Dark**。
3. 命令面板运行 **Preferences: File Icon Theme** → 选择 **Chalk Icons**。

### 可选：极简布局与细字体

```bash
python3 extras/apply-layout.py               # 应用布局 + Chalk Light
python3 extras/apply-layout.py --theme dark  # 应用布局 + 切到 Charcoal Dark
python3 extras/apply-layout.py --theme light
python3 extras/apply-layout.py --revert      # 恢复到首次应用前的原始 settings.json
```

脚本会在首次运行时保存原始设置 `settings.json.bak-chalk-original`（供 `--revert` 使用），每次运行还会生成带时间戳的备份；随后合并 [`extras/layout-settings.json`](./extras/layout-settings.json) 并移除会覆盖主题的旧蓝色当前行自定义高亮。Windows / Linux 路径自动适配，也可用 `--settings` 手动指定。

主要设置：

| 设置 | 值 | 作用 |
| --- | --- | --- |
| `workbench.colorTheme` | `Chalk Light` / `Charcoal Dark` | 选择主题 |
| `workbench.iconTheme` | `chalk-icons` | 启用 Chalk Icons（自动适配明暗） |
| `workbench.experimental.modernUI` | `false` | 关闭 VS Code 2026 的悬浮卡片分栏、圆角与缝隙，恢复一整块平面 |
| `workbench.shadows` | `false` | 去掉侧栏 / 面板阴影 |
| `window.commandCenter` | `false` | 去掉标题栏中间的命令 / 标题框 |
| `workbench.layoutControl.enabled` | `false` | 去掉右上角布局按钮 |
| `workbench.activityBar.location` | `default` | 活动栏保持在左侧竖直 |
| `workbench.activityBar.compact` | `true` | 活动栏紧凑尺寸：图标 16px（原生 24px）、栏宽 36px（原生 48px）、单格高 28px（原生 48px） |
| `workbench.fontAliasing` | `antialiased` | **macOS 专用**：字体改为灰度平滑，官方说明是让文字整体显得更轻、更细 |
| `window.zoomLevel` | `-0.5` | 界面缩到约 91%（13px → 约 11.9px）；嫌小可删掉这一行或改成 `-0.25` |
| `workbench.tips.enabled` | `false` | 空编辑器不显示大 Logo 与快捷键提示 |
| `workbench.startupEditor` | `none` | 启动不自动打开欢迎页 |
| `workbench.tree.renderIndentGuides` | `none` | 文件树不画竖向缩进参考线 |
| `workbench.secondarySideBar.defaultVisibility` | `hidden` | 新工作区不自动弹出右侧聊天栏 |
| `workbench.view.alwaysShowHeaderActions` | `false` | 侧栏标题右侧 `…` 只在悬停时出现 |
| `explorer.decorations.colors` / `.badges` | `false` | 资源管理器文件名不染 Git 颜色、不显示 M/U 徽章（源代码管理面板不受影响） |

> **关于字体显粗**：VS Code 没有界面字重设置项。macOS 上把 `workbench.fontAliasing` 设为 `antialiased` 会从次像素平滑切到灰度平滑，文字整体变细；再配合 `window.zoomLevel: -0.5` 把 13px 默认字号缩到约 12px，就接近紧凑型原生编辑器的观感。两项都删掉即可恢复 VS Code 默认。

### 色板速查

| 用途 | Chalk Light | Charcoal Dark |
| --- | --- | --- |
| 界面底色 | `#FFFFFF` | `#101114` |
| 菜单 / 悬浮窗 / 命令面板 | `#FFFFFF` | `#17191D` |
| 主文字 / 代码文字 | `#444D57` / `#24292E` | `#DFE1E5` / `#E6EDF3` |
| 次级文字与图标 / 弱化 | `#6A737E` / `#959DA5` | `#8C9098` / `#757B86` |
| 分隔线 / 边框 | `#EDEDED` / `#DADCDF` | `#22252A` / `#2B2F37` |
| 悬停 / 按下 | `#F4F4F4` / `#EDEDED` | `#1A1C21` / `#23262D` |
| 强调色（焦点、链接、光标、当前面板下划线） | `#8454D4` | `#A685F5` |
| 实心按钮 / 徽章 | `#8454D4` 白字 | `#8454D4` 白字 |
| 列表选中 / 编辑器选区 | `#F2EEFC` / `#8454D440` | `#8454D42E` / `#A685F540` |
| Git 新增 / 修改 / 删除 / 冲突 | `#28A745` / `#005CC5` / `#D73A49` / `#E36209` | `#3FB950` / `#58A6FF` / `#FF7B72` / `#FFA657` |
| 语法：关键字 / 字符串 / 数字与内置 / 函数 / 类型与变量 / 注释 / 标签 | `#D73A49` / `#032F62` / `#005CC5` / `#6F42C1` / `#E36209` / `#6A737D` / `#22863A` | `#FF7B72` / `#A5D6FF` / `#79C0FF` / `#D2A8FF` / `#FFA657` / `#9198A1` / `#7EE787` |

### 目录结构

```
.
├── package.json                    # VS Code 扩展清单（2 个颜色主题 + 1 个图标主题）
├── themes/
│   ├── chalk-light-color-theme.json
│   └── charcoal-dark-color-theme.json
├── icons/
│   ├── icon-theme.json             # 默认段 = 深色图标，light 段 = 浅色覆盖
│   ├── light/*.svg                 # 54 个浅色主题图标
│   └── dark/*.svg                  # 54 个深色主题图标
├── docs/                           # 效果示意图
├── extras/                         # 极简布局设置 + 应用脚本
├── install.sh                      # 安装 VSIX + 应用布局
├── CHANGELOG.md
├── LICENSE
└── README.md
```

### 从源码打包

```bash
git clone https://github.com/Qiuzg/chalk-charcoal-vscode.git
cd chalk-charcoal-vscode
npx @vscode/vsce package
code --install-extension chalk-charcoal-1.0.0.vsix
```

### 许可与致谢

[MIT](./LICENSE) © 2026 Qiuzg，第三方归属见 [THIRD_PARTY_NOTICES.md](./THIRD_PARTY_NOTICES.md)。

- 浅色 / 深色语法高亮 `tokenColors` 分别改自 [GitHub Theme for VS Code](https://github.com/primer/github-vscode-theme) 的 Light 与 Dark Default（MIT）。
- 基础颜色键集合来自 VS Code 内置的 Light Modern / Light 2026 / Dark Modern / Dark 2026 主题（MIT），并统一重配为两套主题的色板。
- `icons/` 下图标与 `docs/` 下示意图均为本项目原创。
