from __future__ import annotations
from pathlib import Path
from courseforge.renderer.podcast import PodcastRenderer

import typer

from courseforge import __version__
from courseforge.compiler import Builder
from courseforge.parser.markdown import MarkdownParser
from courseforge.renderer.markdown import MarkdownRenderer

app = typer.Typer(
    name="courseforge",
    help="CourseForge - Build educational content once. Publish everywhere.",
    no_args_is_help=True,
)


@app.callback()
def callback() -> None:
    """CourseForge CLI."""
    pass


@app.command()
def version() -> None:
    """Show CourseForge version."""
    typer.echo(__version__)


@app.command()
def render(path: Path) -> None:
    """Render a Markdown document."""

    markdown = path.read_text(encoding="utf-8")

    chapter = MarkdownParser().parse(markdown)

    output = MarkdownRenderer().render(chapter)

    typer.echo(output)

@app.command()
def podcast(path: Path) -> None:
    """
    Generate a podcast script from a Markdown document.
    """

    markdown = path.read_text(encoding="utf-8")

    chapter = MarkdownParser().parse(markdown)

    output = PodcastRenderer().render(chapter)

    typer.echo(output)
    
@app.command()
def parse(path: Path) -> None:
    """Parse a Markdown document."""

    markdown = path.read_text(encoding="utf-8")

    chapter = MarkdownParser().parse(markdown)

    node_count = sum(len(section.nodes) for section in chapter.sections)

    typer.echo(f"Chapter: {chapter.title}")
    typer.echo(f"Sections: {len(chapter.sections)}")
    typer.echo(f"Nodes: {node_count}")


@app.command()
def build(path: Path) -> None:
    """Run the CourseForge build pipeline."""

    typer.echo("Building...\n")

    Builder().build(path)

    typer.echo("✓ Parsed")
    typer.echo("✓ Validated")
    typer.echo("✓ Rendered\n")
    typer.echo("Done.")


def main() -> None:
    app()


if __name__ == "__main__":
    main()