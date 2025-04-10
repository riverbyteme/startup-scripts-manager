import shlex
from src.ssm import build_parser


def test_build_parser_has_commands():
    p = build_parser()
    for cmd in ("init", "add", "list", "run"):
        args = p.parse_args([cmd] if cmd != "add" else [cmd, "x.sh"])  # smoke
        assert getattr(args, "fn", None)

