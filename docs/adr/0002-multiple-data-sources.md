# ADR-0002: Combine Kp from two providers

## Context
A single provider can be unavailable, late or change its format.

## Decision
Read Kp from NOAA and GFZ Potsdam, each through its own adapter behind one port.
Merge by time interval, prefer GFZ (the official Kp producer) and flag records
that differ by more than one step of the Kp scale.

## Alternatives
NOAA only: simpler, but a single point of failure and no cross-check.
Averaging the values: produces numbers that neither provider published.

## Consequences
Collection survives one provider failing. We maintain two parsers and a merge rule.
