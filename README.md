# Civic Pulse

Live public-data aggregator for climate, air quality, earthquake hazards, and open government data.

## Live Endpoints

Base URL: `https://an-lin-civic-pulse.moonlightlabs.workers.dev`

- `GET /health` — Service health check
- `GET /climate?lat=38.9072&lon=-77.0369` — Live weather & climate data (Open-Meteo)
- `GET /air?lat=52.52&lon=13.41` — Live air quality (`pm10`, `pm2_5`, `nitrogen_dioxide`, `ozone`, `european_aqi` via Open-Meteo Air Quality API)
- `GET /hazards?min_magnitude=4.5&limit=5` — Live global earthquake hazards (USGS Earthquake Hazards API)
- `GET /gov?q=climate` — Live US Federal Register documents
- `GET /v1/pulse` — Combined live civic pulse snapshot

## Dashboard

Live GitHub Pages dashboard: https://themoonlightlabs.github.io/civic-pulse/
