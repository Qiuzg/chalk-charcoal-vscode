#!/usr/bin/env python3
"""Merge the Chalk & Charcoal minimal layout preset into VS Code's settings.json.

Usage:
  python3 apply-layout.py               # apply layout + Chalk Light (saves original settings first)
  python3 apply-layout.py --theme dark  # apply layout + switch to Charcoal Dark
  python3 apply-layout.py --theme light
  python3 apply-layout.py --revert      # restore the settings.json from before the first apply
  python3 apply-layout.py --settings /path/to/settings.json

What it does:
  * On first run, stores a snapshot of the untouched settings.json as
    settings.json.bak-chalk-original (used by --revert).
  * On every run, also creates a timestamped backup settings.json.bak-chalk-YYYYmmdd-HHMMSS.
  * Merges extras/layout-settings.json into settings.json.
  * Removes the old blue current-line overrides from workbench.colorCustomizations,
    because they would override the theme's own line highlight.
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import shutil
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
PRESET_FILE = os.path.join(HERE, "layout-settings.json")
THEMES = {"light": "Chalk Light", "dark": "Charcoal Dark"}
BACKUP_PREFIX = ".bak-chalk-"

# Custom color keys that would hide the theme's own current-line style
CONFLICTING_CUSTOM_COLORS = (
    "editor.lineHighlightBackground",
    "editor.lineHighlightBorder",
)


def default_settings_path() -> str:
    if sys.platform == "darwin":
        base = os.path.expanduser("~/Library/Application Support/Code/User")
    elif os.name == "nt":
        base = os.path.join(os.environ.get("APPDATA", ""), "Code", "User")
    else:
        base = os.path.expanduser("~/.config/Code/User")
    return os.path.join(base, "settings.json")


def strip_jsonc(text: str) -> str:
    """Strip // and /* */ comments and trailing commas (outside of strings)."""
    out = []
    i, n = 0, len(text)
    in_str = False
    while i < n:
        c = text[i]
        if in_str:
            out.append(c)
            if c == "\\" and i + 1 < n:
                out.append(text[i + 1])
                i += 2
                continue
            if c == '"':
                in_str = False
            i += 1
            continue
        if c == '"':
            in_str = True
            out.append(c)
            i += 1
        elif c == "/" and i + 1 < n and text[i + 1] == "/":
            while i < n and text[i] not in "\r\n":
                i += 1
        elif c == "/" and i + 1 < n and text[i + 1] == "*":
            end = text.find("*/", i + 2)
            i = n if end == -1 else end + 2
        else:
            out.append(c)
            i += 1
    s = "".join(out)
    res, in_str = [], False
    for idx, c in enumerate(s):
        if c == '"' and (idx == 0 or s[idx - 1] != "\\"):
            in_str = not in_str
        if c == "," and not in_str:
            rest = s[idx + 1 :].lstrip()
            if rest[:1] in ("}", "]"):
                continue
        res.append(c)
    return "".join(res)


def load_jsonc(path: str) -> dict:
    if not os.path.exists(path):
        return {}
    raw = open(path, encoding="utf-8").read()
    if not raw.strip():
        return {}
    return json.loads(strip_jsonc(raw))


def apply(settings_path: str, theme: str | None = None) -> None:
    preset = json.load(open(PRESET_FILE, encoding="utf-8"))
    if theme:
        preset["workbench.colorTheme"] = THEMES[theme]
    data = load_jsonc(settings_path)
    folder = os.path.dirname(settings_path)
    os.makedirs(folder, exist_ok=True)

    original = settings_path + BACKUP_PREFIX + "original"
    backup = None
    if os.path.exists(settings_path):
        # Keep one untouched snapshot from before the first apply, for --revert
        if not os.path.exists(original):
            shutil.copy2(settings_path, original)
            print(f"Saved original settings: {original}")
        backup = f"{settings_path}{BACKUP_PREFIX}{time.strftime('%Y%m%d-%H%M%S')}"
        shutil.copy2(settings_path, backup)

    changed = []
    for k, v in preset.items():
        if data.get(k) != v:
            changed.append((k, data.get(k, "<unset>"), v))
            data[k] = v

    cc = data.get("workbench.colorCustomizations")
    if isinstance(cc, dict):
        removed = [k for k in CONFLICTING_CUSTOM_COLORS if k in cc]
        for k in removed:
            cc.pop(k)
        if not cc:
            data.pop("workbench.colorCustomizations", None)
        elif removed:
            data["workbench.colorCustomizations"] = cc

    with open(settings_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)
        f.write("\n")

    print(f"Updated: {settings_path}")
    if backup:
        print(f"Backup:  {backup}")
    if changed:
        print("Changes:")
        for k, old, new in changed:
            print(f"  {k}: {old} -> {new}")
    else:
        print("Layout settings already match the preset; nothing to change.")
    print("If VS Code does not refresh immediately, run \"Developer: Reload Window\" from the Command Palette.")


def revert(settings_path: str) -> None:
    original = settings_path + BACKUP_PREFIX + "original"
    if os.path.exists(original):
        source = original
    else:
        backups = sorted(glob.glob(glob.escape(settings_path) + BACKUP_PREFIX + "[0-9]*"))
        if not backups:
            print("No layout backup found; nothing to revert.")
            sys.exit(1)
        source = backups[0]
    shutil.copy2(source, settings_path)
    print(f"Restored original settings from: {source}")
    print("If VS Code does not refresh immediately, run \"Developer: Reload Window\" from the Command Palette.")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--revert", action="store_true", help="restore settings.json from before the first apply")
    ap.add_argument("--theme", choices=["light", "dark"], help="also switch color theme: light = Chalk Light, dark = Charcoal Dark")
    ap.add_argument("--settings", default=default_settings_path(), help="path to settings.json")
    args = ap.parse_args()
    if args.revert:
        revert(args.settings)
    else:
        apply(args.settings, args.theme)


if __name__ == "__main__":
    main()
