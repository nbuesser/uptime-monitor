# Uptime-Monitor

[![Tests](https://github.com/nbuesser/uptime-monitor/actions/workflows/tests.yml/badge.svg)](https://github.com/nbuesser/uptime-monitor/actions/workflows/tests.yml)

Überwacht Websites, misst ihre Antwortzeit und schlägt Alarm, wenn eine länger als eine Minute nicht erreichbar ist.

![Dashboard](docs/dashboard.png)

## Architektur

```mermaid
flowchart LR
    M[Monitor<br>Python] -->|prüft alle 30 s| W[Websites]
    P[Prometheus] -->|holt Messwerte alle 15 s| M
    G[Grafana<br>Dashboard] -->|fragt Daten ab| P
    P -->|prüft Regel| A[Alarm<br>WebsiteOffline]
```

## Starten

Voraussetzung: Docker

```bash
git clone https://github.com/nbuesser/uptime-monitor.git
cd uptime-monitor
docker compose up -d
```

| Dienst | Adresse |
| --- | --- |
| Dashboard (erster Login: admin / admin) | http://localhost:3000/d/uptime-monitor |
| Alarme | http://localhost:9090/alerts |
| Messwerte | http://localhost:8000/metrics |

Stoppen mit `docker compose down`.

## Technik

- **Python** prüft die Websites und stellt die Messwerte bereit
- **Prometheus** sammelt die Messwerte und prüft die Alarmregel
- **Grafana** zeigt das Dashboard, automatisch aus Files eingerichtet
- **Docker Compose** startet alles mit einem Befehl
- **GitHub Actions** führt die Tests bei jedem Push aus

Die Adresse `gibt-es-nicht.example` ist absichtlich nicht erreichbar, um den Alarm zu zeigen.

## Was ich gelernt habe

- Container erreichen sich über ihren Dienstnamen: Grafana findet Prometheus unter `prometheus:9090`, nicht unter `localhost`.
- In YAML entscheidet die Einrückung, ob ein File funktioniert. Das hat mich beim Workflow und bei Docker Compose am meisten aufgehalten.
- Mit GitHub Actions laufen meine Tests bei jedem Push automatisch. Der erste Lauf ist fehlgeschlagen, und ich konnte den Fehler finden und beheben.
