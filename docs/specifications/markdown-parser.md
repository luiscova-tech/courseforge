# Markdown Parser Specification

Version: 0.1

Status: Draft

## Purpose

The Markdown Parser converts Markdown documents into CourseForge models.

Version 0.1 intentionally supports only a minimal subset of Markdown.

## Supported Elements

- H1 → Chapter
- H2 → Section
- Paragraph → Node(kind="paragraph")
- Bullet List → Node(kind="list")

## Unsupported (v0.1)

- Images
- Tables
- Code blocks
- Links
- HTML
- Footnotes
- Admonitions

These will be added in future releases.

## Output

The parser shall return a fully populated `Chapter` model.