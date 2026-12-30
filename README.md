# alert-enrichment-python

Python script that enriches security alerts with indicator (IOC) lookups. Uses sample data and a local reputation list, so it runs without any API keys.

## Usage
```bash
python enrich_alerts.py sample_alerts.json ioc_reputation.json
```

## Data note
All alerts and indicators are synthetic. Replace the local reputation file with your approved threat intelligence source.
