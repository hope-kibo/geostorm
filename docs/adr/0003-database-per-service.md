# ADR-0003: One PostgreSQL database per service

## Context
Each service must own its data and be able to change its schema on its own.

## Decision
Every service that stores data gets its own database. Other services use its
REST API or events, never its tables.

## Alternatives
One shared database: easier joins and less infrastructure, but services become
coupled through the schema.

## Consequences
Clear ownership and independent changes. More containers, no cross-service
joins, and data between services is only eventually consistent.
