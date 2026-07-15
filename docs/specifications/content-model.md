# CourseForge Content Model

Version: 0.1

Status: Draft

---

# Purpose

This specification defines the minimum content model required by CourseForge v0.1.

The goal is to support books, manuals, documentation, podcast scripts, and educational content without introducing unnecessary complexity.

This specification is intentionally conservative.

Additional object types will be introduced in future versions.

---

# Design Principles

The content model should be:

- simple
- composable
- renderer-independent
- domain-independent
- easy to serialize
- easy to validate

---

# Object Hierarchy

```
Library
    └── Work
            └── Part
                    └── Chapter
                            └── Section
                                    └── Node
```

---

# Library

A Library represents a collection of educational works.

Examples:

- NAPLEX Audio Companion
- Internal Medicine Review
- BCPS Study System

Fields

- id
- title
- description
- version
- works

---

# Work

A Work is a publishable educational product.

Examples:

- Book
- Podcast Series
- Workbook

Fields

- id
- title
- subtitle
- description
- author
- parts

---

# Part

A Part organizes related chapters.

Examples

- Foundations
- Cardiology
- Calculations

Fields

- id
- title
- chapters

---

# Chapter

A Chapter teaches one coherent topic.

Fields

- id
- title
- summary
- sections

---

# Section

A Section groups related instructional material.

Examples

- Overview

- Mechanism

- Treatment

- Monitoring

Fields

- id
- title
- nodes

---

# Node

A Node is the smallest meaningful educational object.

Nodes should contain educational meaning but not presentation.

Fields

- id
- type
- content
- metadata

---

# Node Types (v0.1)

Only five node types are supported.

## Paragraph

Narrative instructional content.

---

## Heading

A heading inside a section.

---

## Bullet List

Ordered or unordered educational lists.

---

## Quote

Highlighted content.

---

## Code Block

Literal code or terminal commands.

---

# Future Node Types

The following are intentionally deferred.

- Patient Case

- Clinical Pearl

- Calculation

- Dialogue

- Formula

- Quiz

- Rapid Recall

- Image

- Table

- Reference

These will be introduced through plugins in future versions.

---

# Design Rule

The core model should remain small.

Domain-specific educational content belongs in plugins rather than the core engine.