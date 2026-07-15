from pathlib import Path

from typer.testing import CliRunner

from courseforge.cli.app import app

runner = CliRunner()


def test_build_command():
    example = Path("examples/chapter.md")

    result = runner.invoke(app, ["build", str(example)])

    assert result.exit_code == 0

    assert "Building..." in result.stdout
    assert "Parsed" in result.stdout
    assert "Validated" in result.stdout
    assert "Rendered" in result.stdout
    assert "Done." in result.stdout
