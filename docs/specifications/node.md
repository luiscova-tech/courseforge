# Node Specification

Version: 0.1

Status: Draft

## Purpose

A Node is the smallest meaningful unit of educational content.

Nodes represent meaning, not presentation.

Renderers decide how a Node appears.

## Responsibilities

A Node shall:

- inherit from BaseModel
- have a kind
- contain content
- contain metadata
- be serializable
- be validatable

## Non-Responsibilities

A Node shall not:

- know about Markdown
- know about HTML
- know about PDF
- know about Podcasts
- know about rendering

## Fields

- id
- kind
- content
- metadata