# BaseModel Specification

Version: 0.1

Status: Draft

## Purpose

BaseModel defines the minimum behavior shared by all CourseForge models.

Every public model in CourseForge must inherit from BaseModel.

## Responsibilities

A BaseModel shall:

- provide a unique identifier
- support serialization
- support validation
- support metadata
- provide a consistent representation
- remain renderer-independent
- remain domain-independent

## Non-Responsibilities

BaseModel shall not:

- know about Markdown
- know about PDF
- know about podcasts
- know about NAPLEX
- perform rendering
- perform parsing

BaseModel represents data only.

Rendering and parsing belong elsewhere.
