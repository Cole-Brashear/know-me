#!/usr/bin/env python3
"""Connect Claude Code to a folder of notes about the user.

setup.py            create ~/know-me and connect it
setup.py --remove   disconnect it, leaving the notes alone
"""
import argparse
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STARTERS = {
    "me.md": "# About me\n\n",
    "index.md": "# Notes\n\nOne line per note: what's in it, so Claude knows when to open it.\n\n",
}


def permission_rules(folder):
    try:
        path = "~/" + folder.relative_to(Path.home()).as_posix()
    except ValueError:
        path = "//" + folder.as_posix().replace(":", "").lstrip("/")
    return [f"Read({path}/**)", f"Edit({path}/**)"]


def load_settings(path):
    if not path.exists() or not path.read_text(encoding="utf-8").strip():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(data, dict):
            return data
    except ValueError:
        pass
    sys.exit(f"Stopped, nothing changed: {path} isn't valid JSON. Fix it, then run this again.")


def save_settings(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        backup = path.with_name(path.name + ".before-know-me")
        if not backup.exists():
            backup.write_bytes(path.read_bytes())
    temp = path.with_name(path.name + ".tmp")
    temp.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    os.replace(temp, path.resolve())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--remove", action="store_true")
    ap.add_argument("--folder", type=Path, default=Path.home() / "know-me")
    ap.add_argument("--claude-dir", type=Path,
                    default=Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude"))
    args = ap.parse_args()

    folder = args.folder.expanduser().resolve()
    claude = args.claude_dir.expanduser().resolve()
    rule = claude / "rules" / "know-me.md"
    settings_path = claude / "settings.json"
    settings = load_settings(settings_path)
    wanted = permission_rules(folder)

    if args.remove:
        rule.unlink(missing_ok=True)
        perms = settings.get("permissions", {})
        if any(r in perms.get("allow", []) for r in wanted):
            perms["allow"] = [r for r in perms["allow"] if r not in wanted]
            save_settings(settings_path, settings)
        print(f"Disconnected. The notes are still in {folder}")
        return

    (folder / "notes").mkdir(parents=True, exist_ok=True)
    for name, text in STARTERS.items():
        if not (folder / name).exists():
            (folder / name).write_text(text, encoding="utf-8")

    allow = settings.setdefault("permissions", {}).setdefault("allow", [])
    missing = [r for r in wanted if r not in allow]
    if missing:
        allow.extend(missing)
        save_settings(settings_path, settings)

    imports = "".join(
        "@" + (folder / n).as_posix().replace(" ", "\\ ") + "\n\n" for n in STARTERS)
    rule.parent.mkdir(parents=True, exist_ok=True)
    text = (HERE / "rule.md").read_text(encoding="utf-8").replace("{folder}", folder.as_posix())
    rule.write_text(text + imports, encoding="utf-8")
    print(f"Ready. Notes: {folder}\nClaude reads them through: {rule}")


if __name__ == "__main__":
    main()
