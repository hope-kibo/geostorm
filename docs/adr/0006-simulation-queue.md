# ADR-0006: Job queue with replicated simulation workers

## Context
Many users may submit ensemble simulations at once. The API must answer quickly
and capacity must grow with demand.

## Decision
The API stores a simulation as PENDING and puts its id on a durable RabbitMQ
queue. Several identical workers consume that queue (competing consumers).
A worker acknowledges a job only after the result is saved, takes one job at a
time and skips jobs that are already completed.

## Alternatives
Computing inside the HTTP request: blocks the client and cannot scale apart.  
Database replication: helps with reads, but does not add computing capacity.

## Consequences
Add workers to add capacity. A job from a crashed worker is delivered again, so
processing must be idempotent. The client has to ask for the status. The single
database and broker remain single points of failure.
