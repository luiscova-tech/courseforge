from __future__ import annotations

import typer

from courseforge import __version__

app = typer.Typer(
    name="courseforge",
    help="CourseForge - Build educational content once. Publish everywhere.",
    no_args_is_help=True,
)


@app.callback()
def callback() -> None:
    """CourseForge CLI."""
    pass


@app.command("version")
def version() -> None:
    """Show CourseForge version."""
    typer.echo(__version__)


def main() -> None:
    app()


if __name__ == "__main__":
    main()