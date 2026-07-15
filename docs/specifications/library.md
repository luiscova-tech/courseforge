# Library Specification

Version: 0.1

Status: Draft

## Purpose

A Library is the root container of educational content.

A Library contains one or more Works.

## Responsibilities

A Library shall:

- inherit from BaseModel
- have a title
- have an optional description
- have a version
- contain zero or more Works

## Fields

- id
- title
- description
- version
- works