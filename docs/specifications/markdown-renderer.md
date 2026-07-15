# Markdown Renderer Specification

Version: 0.1

Status: Draft

## Purpose

The Markdown Renderer converts CourseForge models into Markdown.

Version 0.1 supports rendering a single Chapter.

## Supported Models

- Chapter
- Section
- Node(kind="paragraph")

## Output

The renderer shall produce valid Markdown.

## Rules

Chapter title → H1

Section title → H2

Paragraph node → paragraph

Blank line between sections.

## Example

Input

Chapter
    Hypertension

    Section
        Overview

        Paragraph
            This is hypertension.

Output

# Hypertension

## Overview

This is hypertension.