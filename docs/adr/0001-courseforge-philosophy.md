# ADR-0001: CourseForge Philosophy

Status: Accepted

## Context

Educational content is often duplicated across multiple formats such as books, websites, podcasts, PDFs, slide decks, GPT knowledge, and study guides.

This duplication increases maintenance cost and leads to inconsistent content over time.

## Decision

CourseForge will treat structured educational content as the single source of truth.

All published outputs shall be generated from that source through renderers.

## Consequences

Benefits:

- One source of truth
- Consistent outputs
- Easier maintenance
- Reusable publishing engine
- Domain-independent architecture

Tradeoffs:

- Requires structured content
- Requires renderer development
- Initial setup is more involved

## Guiding Principle

Build once.

Publish everywhere.
