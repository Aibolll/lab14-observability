# AppDown Runbook

## Meaning
Prometheus cannot scrape the application.

## Impact
The application is unavailable to users.

## Investigation
1. Check container status:
   docker compose ps
2. Inspect application logs:
   docker compose logs --tail=50 lab14-app
3. Check Prometheus:
   up{job="lab14-app"}

## Resolution
Start the application:
docker compose start lab14-app

Verify recovery:
curl http://localhost:8000/healthz

Check that AppDown resolves in Alertmanager.

## Escalation
Contact the infrastructure administrator if recovery fails.
