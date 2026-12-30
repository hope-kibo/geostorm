# ADR-0005: O'Brien-McPherron form of the Burton model

## Context
Simulations need a documented model that uses the collected data and can be
explained and tested.

## Decision

Estimate the Dst index with the Burton (1975) equation:

$\frac{dDst^*}{dt} = Q - \frac{Dst^*}{\tau}$

using the coefficients of O'Brien and McPherron (2000):

- $E_y = \frac{V \cdot \max(-B_z, 0)}{1000}$ (mV/m)
- $Q = -4.4(E_y - 0.49)$ (nT/h), if $(E_y > 0.49)$, otherwise 0
- $\tau = 2.40 \exp\left(\frac{9.74}{4.69 + E_y}\right)$ (hours)
- $Dst = Dst^* + 7.26\sqrt{P} - 11$, $(P = 1.6726 \times 10^{-6} n V^2)$ (nPa)

For constant conditions the equation is solved exactly.

## Alternatives
Global magnetosphere (MHD) models: far too complex and expensive.
Machine learning: needs training work and is harder to explain.

## Consequences
Fast, testable and explainable. It is an empirical estimate, not a forecast:
it assumes constant input conditions and is less reliable for very strong
storms (Dst below about -150 nT). A single run takes milliseconds, so heavy
load will come from many runs or from ensembles of perturbed inputs.
