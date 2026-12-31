## How it works

1. Loads sample alerts and a local reputation file.
2. Looks up each alert's indicator (IP address or domain).
3. Adds an enrichment result and a priority to each alert: "high" for malicious indicators, "normal" otherwise.

## Sample output

```json
{
  "id": "A-1001",
  "rule": "Encoded PowerShell",
  "host": "WS-042",
  "indicator": "203.0.113.45",
  "enrichment": {
    "verdict": "malicious",
    "source": "sample-feed"
  },
  "priority": "high"
}
```

## Next steps
- Connect to a real threat intelligence API using an environment variable for the key
- Add a summary of alerts by priority
