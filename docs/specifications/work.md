# Work Specification

Version: 0.1

Status: Draft

## Purpose

A Work is a publishable educational product.

Examples:

- Book
- Podcast Series
- Workbook
- Course

## Responsibilities

A Work shall:

- inherit from BaseModel
- have a title
- have an optional subtitle
- have an optional description
- have an optional author
- contain zero or more Parts

## Fields

- id
- title
- subtitle
- description
- author
- parts