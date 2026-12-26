# ADR-0001: Event-driven microservices with hexagonal services

## Context
GeoStorm collects data from several external providers, runs simulations that
can take a long time, analyses the results and sends alerts. These parts have
different load and failure behaviour. The project is built by one student in
about three weeks.

## Decision
Four services (Data Acquisition, Simulation, Analysis, Notification), each with
its own data and a hexagonal structure (domain, application, infrastructure,
api). Services use REST for immediate answers and RabbitMQ for background work
and events. Simulation workers can be replicated and share one queue.

## Quality-attribute scenarios

| | Scalability | Availability |
|---|---|---|
| Source | several users | external data provider |
| Stimulus | 20 simulations submitted at once | provider stops responding |
| Artifact | simulation service | data acquisition service |
| Environment | peak load | normal operation |
| Response | jobs are queued and shared among workers | other sources and stored data stay usable; collection retries |
| Measure | each request accepted in under 2 s; no job lost | no stored record lost; collection resumes automatically |

## Alternatives
**Modular monolith.** Simpler to build, test and deploy, and a reasonable choice
for one developer. Rejected because simulation workers must scale separately
from the rest, and a failure in one part should not stop the others.

**Modular monolith with a separate simulation service.** Covers the scaling need
with less work. Rejected because acquisition and notification also depend on
external systems that fail independently. This is the fallback if the schedule
does not allow four services.

## Consequences
Gains: independent scaling and failure isolation, clear data ownership.

Costs: more infrastructure, eventual consistency, duplicate messages that
require idempotent consumers, and harder testing and debugging.