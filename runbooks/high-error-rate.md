# HighErrorRate Runbook

## Meaning
The application returns too many HTTP 5xx responses.

## Impact
Users may be unable to retrieve orders.

## Investigation
1. Check the error ratio in Grafana.
2. Check active alerts in Prometheus.
3. Inspect application logs:
   docker compose logs --tail=50 lab14-app
4. Find failed requests in Loki:
   {service="lab14-app"} | json | status >= 500

## Resolution
Disable fault injection:
curl -X POST http://localhost:8000/chaos -H 'Content-Type: application/json' -d '{"error_rate":0,"slow_ms":0}'

Verify that the error ratio decreases and the alert resolves.

## Escalation
Contact the application developer if errors persist.
