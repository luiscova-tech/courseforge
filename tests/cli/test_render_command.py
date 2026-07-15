from pathlib import Path

from typer.testing import CliRunner

from courseforge.cli.app import app

runner = CliRunner()


def test_render_command():
    example = Path("examples/chapter.md")

    result = runner.invoke(app, ["render", str(example)])

    assert result.exit_code == 0
    assert "# Hypertension" in result.stdout
    assert "## Overview" in result.stdout
    assert "Lifestyle modification" in result.stdout
