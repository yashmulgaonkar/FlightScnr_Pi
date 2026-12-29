# ISS screen sources

The world chart is the same tile basemap as the tracked-flight route map.
The ground track, the position readout, and the next pass are computed in
FlightScnr with SGP4 (the `sgp4` Python package) from the station's orbital
elements. No API key.

- Orbital elements: CelesTrak (https://celestrak.org), Dr. T.S. Kelso, then
  https://api.wheretheiss.at/v1/satellites/25544/tles if that feed fails.
- Crew: https://corquaid.github.io/international-space-station-APIs/JSON/people-in-space.json
- Station marker: `assets/iss.png`, tinted to the display aircraft color
  (the yellow blip).
- HUD label colors follow filbot/iss-tracker
  (https://github.com/filbot/iss-tracker).
