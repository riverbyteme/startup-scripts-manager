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
