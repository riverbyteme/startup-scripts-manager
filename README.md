# Startup Scripts Manager

A small CLI to organize and run personal startup scripts on macOS/Linux.

## Install

- Put `bin/ssm` on your `PATH`.

## Usage

- `ssm init` — create `~/.ssm` folders
- `ssm add path/to/script.sh --profile work`
- `ssm list`
- `ssm run --profile work`

Scripts run with `SSM_PROFILE` in the environment.

## Notes

- Config lives in `~/.ssm` with a simple `config.json`.
- Profiles are arrays of script names stored under `~/.ssm/scripts`.
- You can rename on add with `--name`.

## Roadmap

- Export profile to shell snippet
- Optional per-script timeouts
- Simple TUI for toggling scripts
