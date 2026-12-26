# GeoStorm
 
**EN:** Platform for Monitoring, Analysis and Simulation of Geomagnetic Activity  
**RO:** Platformă pentru monitorizarea, analiza și simularea activității geomagnetice
  
## Problem
 
Solar activity can disturb Earth's magnetic field and affect GPS, radio
communications, satellites and power grids. Public data about it exists, but it
is spread across several providers and formats. GeoStorm collects and cleans
this data, analyses it, simulates hypothetical storm scenarios and sends alerts.
 
## Planned architecture
 
Event-driven microservices, each with a hexagonal internal structure:
 
| Service | Responsibility |
|---|---|
| Data Acquisition | collects, cleans and merges data from several sources |
| Simulation | runs storm scenarios in the background |
| Analysis | computes indicators and detects intense activity |
| Notification | creates alerts and sends them through Telegram |
 
Services communicate through REST and RabbitMQ. Each one owns its data.
 
## Status
 
Project setup. Run and test instructions will be added with the first service.
 