import pytest

from bourbaki.application.cli import CommandLineInterface


@pytest.mark.parametrize("args", [["mono"], ["mono", "dag"]])
def test_incomplete_subcommand_shows_group_help(args, capsys):
    cli = CommandLineInterface(prog="rr", require_subcommand=True)

    @cli.subcommand(command_prefix=("mono", "dag"))
    def build():
        pytest.fail("A command prefix should not execute a subcommand")

    assert cli.run(args) is None
    help_text = capsys.readouterr().out

    with pytest.raises(SystemExit) as exc:
        cli.run([*args, "--help"])

    assert exc.value.code == 0
    assert help_text
    assert help_text == capsys.readouterr().out
