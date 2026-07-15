from pathlib import Path

from typer.testing import CliRunner

from courseforge.cli.app import app

runner = CliRunner()


def test_parse_command():
    example = Path("examples/chapter.md")

    result = runner.invoke(app, ["parse", str(example)])

    assert result.exit_code == 0
    assert "Hypertension" in result.stdout
    assert "Sections: 2" in result.stdout
    assert "Nodes: 3" in result.stdout
