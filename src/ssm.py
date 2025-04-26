import argparse
import json
import os
import subprocess
from pathlib import Path

HOME = Path.home()
CONFIG_DIR = HOME / ".ssm"
SCRIPTS_DIR = CONFIG_DIR / "scripts"
CONFIG_FILE = CONFIG_DIR / "config.json"

def ensure_dirs():
    CONFIG_DIR.mkdir(exist_ok=True)
    SCRIPTS_DIR.mkdir(exist_ok=True)


def load_config():
    if CONFIG_FILE.exists():
        return json.loads(CONFIG_FILE.read_text())
    return {"profiles": {"default": []}}


def save_config(cfg):
    CONFIG_FILE.write_text(json.dumps(cfg, indent=2))


def cmd_init(args):
    ensure_dirs()
    if not CONFIG_FILE.exists():
        save_config({"profiles": {"default": []}})
    print(f"Initialized at {CONFIG_DIR}")


def cmd_add(args):
    ensure_dirs()
    cfg = load_config()
    prof = args.profile
    cfg.setdefault("profiles", {}).setdefault(prof, [])
    name = args.name or Path(args.path).name
    dest = SCRIPTS_DIR / name
    data = Path(args.path).read_bytes()
    dest.write_bytes(data)
    os.chmod(dest, 0o755)
    if name not in cfg["profiles"][prof]:
        cfg["profiles"][prof].append(name)
    save_config(cfg)
    print(f"Added {name} to profile {prof}")


def cmd_list(args):
    cfg = load_config()
    profs = cfg.get("profiles", {})
    if args.profile and args.profile != "*":
        profs = {args.profile: profs.get(args.profile, [])}
    for prof, items in profs.items():
        print(f"[{prof}]")
        for it in items:
            print(f" - {it}")


def cmd_run(args):
    ensure_dirs()
    cfg = load_config()
    prof = args.profile
    items = cfg.get("profiles", {}).get(prof, [])
    env = os.environ.copy()
    env.update({"SSM_PROFILE": prof})
    for it in items:
        p = SCRIPTS_DIR / it
        if not p.exists():
            print(f"skip missing: {it}")
            continue
        try:
            subprocess.run([str(p)], check=True, env=env)
        except subprocess.CalledProcessError as e:
            print(f"script failed: {it} (exit {e.returncode})")


def build_parser():
    p = argparse.ArgumentParser(prog="ssm", description="Startup Scripts Manager")
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("init", help="Initialize config folders")
    s.set_defaults(fn=cmd_init)

    s = sub.add_parser("add", help="Add script to a profile")
    s.add_argument("path")
    s.add_argument("--name", help="Store under a different name")
    s.add_argument("--profile", default="default")
    s.set_defaults(fn=cmd_add)

    s = sub.add_parser("list", help="List profiles and scripts")
    s.add_argument("--profile", default="*")
    s.set_defaults(fn=cmd_list)

    s = sub.add_parser("run", help="Run scripts for a profile")
    s.add_argument("--profile", default="default")
    s.set_defaults(fn=cmd_run)

    return p


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    args.fn(args)

if __name__ == "__main__":
    main()
