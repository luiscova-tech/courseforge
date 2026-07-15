from pathlib import Path

from typer.testing import CliRunner

from courseforge.cli.app import app

runner = CliRunner()


def test_podcast_command():
    example = Path("examples/chapter.md")

    result = runner.invoke(app, ["podcast", str(example)])

    assert result.exit_code == 0
    assert "Welcome back" in result.stdout
    assert "Today's topic is Hypertension." in result.stdout
    assert "Lifestyle modification" in result.stdout
