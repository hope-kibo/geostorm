# ADR-0004: RabbitMQ events with a transactional outbox

## Context
Other services must learn about new data. Saving to the database and publishing
to a broker are two separate operations, and either one can fail alone.

## Decision
Publish events to a durable topic exchange in RabbitMQ. A service writes the
event to an outbox table in the same transaction as the data. A relay publishes
pending rows and marks them after the broker confirms.

## Alternatives
Direct publish after saving: simpler, but an event is lost if the broker is down.  
REST calls to each consumer: couples the publisher to every consumer.  
Kafka: good for large streams and replay, more than this project needs.

## Consequences
No event is lost while the broker or consumer is missing. Delivery is at least
once, so consumers must be idempotent. Events are delayed until the relay runs.
