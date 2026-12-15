# Call center analytics

A reproducible Python example for reviewing inbound service quality. It generates 30,000 synthetic calls over 30 days using a fixed seed. Caller IDs are random integers. No customer data, API keys or packages are required.

## Run with Python 3.10+

    python report.py
    python -m unittest -v

## Sample output

```json
{
  "inbound": 14964,
  "missed": 2962,
  "reached": 6,
  "miss_rate": 19.79
}
```

The miss rate is the percentage of incoming calls that went unanswered. Outgoing calls never enter the denominator. A successful outgoing call counts as a callback if it reaches the same caller within 30 minutes, inclusive. Each callback resolves at most one missed call, oldest first.

This is a heuristic. An unrelated outbound call can look like a callback, and calls at the end of the observation period have less follow-up time. Production reporting should use explicit call links where available.
