# Civic Pulse

Live public climate (Open-Meteo) and open-government (US Federal Register) aggregator & reproducible CLI.

- **Live Worker API**: https://an-lin-civic-pulse.moonlightlabs.workers.dev
- **Endpoints**: `/health`, `/climate?lat=38.9072&lon=-77.0369`, `/gov?q=climate`
- **Dashboard**: https://themoonlightlabs.github.io/civic-pulse/

## Python CLI
```bash
python3 civic_pulse.py climate --lat 38.9072 --lon -77.0369
python3 civic_pulse.py gov --query climate
```
