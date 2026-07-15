# CourseForge Ubiquitous Language

Version: 0.1

Status: Draft

---

# Purpose

This document defines the canonical vocabulary of CourseForge.

Every concept used by the engine must originate here.

The vocabulary defined in this document is the shared language used by:

- developers
- documentation
- plugins
- renderers
- templates
- AI generators
- validation tools

A concept should never have two names.

Likewise, two concepts should never share one name.

---

# Core Philosophy

CourseForge does not publish files.

CourseForge compiles educational knowledge.

The source material is transformed into an internal representation before being rendered into one or more outputs.

---

# Core Concepts

## Project

A Project is the highest organizational unit.

Examples:

- NAPLEX Audio Companion
- Internal Medicine Review
- Diabetes Bootcamp

A Project contains one or more Works.

---

## Work

A Work is a publishable educational product.

Examples:

- Book
- Podcast Series
- Workbook
- Course

A Work contains Parts.

---

## Part

A Part is a major division within a Work.

Examples:

- Foundations
- Cardiology
- Calculations
- Infectious Diseases

A Part contains Chapters.

---

## Chapter

A Chapter teaches one coherent topic.

Examples:

- Hypertension
- Heart Failure
- Diabetes

A Chapter contains Sections.

---

## Section

A Section groups related instructional content.

Examples:

- Overview
- Treatment
- Monitoring
- Clinical Pearls

A Section contains Nodes.

---

# Node

A Node is the atomic unit of educational content.

Nodes never contain formatting.

Nodes represent meaning.

Everything rendered by CourseForge ultimately comes from Nodes.

---

# Renderer

A Renderer converts Nodes into a specific output format.

Examples:

- Markdown Renderer
- PDF Renderer
- Podcast Renderer
- HTML Renderer
- GPT Renderer

Renderers never change educational meaning.

They only change presentation.

---

# Parser

A Parser converts external content into CourseForge Nodes.

Examples:

Markdown Parser

DOCX Parser

YAML Parser

JSON Parser

Future parsers may include AI-assisted importers.

---

# Visitor

A Visitor traverses the Abstract Learning Tree.

Visitors perform operations such as:

- rendering
- validation
- indexing
- statistics
- search
- translation

Visitors never own content.

---

# Template

A Template defines presentation rules.

Templates never contain educational knowledge.

---

# Plugin

A Plugin extends CourseForge.

Plugins may introduce:

- new Node types
- new Renderers
- new Parsers
- new Validators
- new Exporters

Plugins should never modify the core engine.

---

# Asset

An Asset is external media associated with content.

Examples:

- image
- audio
- video
- diagram
- logo
- icon

Assets are referenced by Nodes.

---

# Metadata

Metadata describes content.

Metadata is not educational content.

Examples:

- author
- duration
- difficulty
- tags
- references
- learning objectives

---

# Output

An Output is the final published artifact.

Examples:

- PDF
- DOCX
- HTML
- EPUB
- Podcast Script
- RSS Feed
- GPT Package

---

# Guiding Principle

Content describes knowledge.

Nodes describe meaning.

Renderers describe presentation.

Outputs describe delivery.

These responsibilities should remain independent.