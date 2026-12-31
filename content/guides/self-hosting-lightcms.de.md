---
title: Selbst-Hosting-Lightcms
description: Wie man selbst Lightcms host
date: '2026-12-31T17:28:59Z'
draft: falsch
keywords:
  - hellcms
  - selbst Hosting
  - selbst Hosting-Lightcms
  - sveltekit
  - Paket
tags:
  - hellcms
  - sich
  - Hosting-
  - Paket
  - öffnen
  - quell
isCJKLanguage: falsch
headless: falsch
slug: selbst-Hosting-Leuchtdioden
---

LightCMS wurde mit SvelteKit gebaut und Vite+ Toolchain wird zur Entwicklung verwendet, SvelteKit ist herstellerneutral in Bezug auf die Entwicklung. Diese Anleitung deckt  
die erforderliche Konfiguration ab, die Bereitstellungsschritte hängen von Ihrem Hosting-Provider ab.

## Anforderungen

- Bun, passend zur in `package.json` deklarierten Version.
- Eine PostgreSQL-Datenbank.
- Eine GitHub OAuth Anwendung für die Anmeldung.
- Ein öffentlicher HTTPS-Ursprung für die Produktion, wie zum Beispiel `https://cms.example.com`.

## Umgebungsvariablen konfigurieren

Stellen Sie diese Variablen in den Umgebungseinstellungen Ihrer Bereitstellungsplattform ein. Nicht überträgt Produktionsgeheimnisse in das Projektarchiv.


| Variable               | Zweck                                                   |
| ---------------------- | ------------------------------------------------------- |
| `Auto-URL`             | Absoluter öffentlicher Ursprung Ihres LightCMS Einsatz. |
| `BETTER_AUTH_SECRET`   | Zufälliges Geheimnis für Besseren Auth.                 |
| `DATABASE_URL`         | PostgreSQL-Verbindungszeichenkette.                     |
| `GITHUB_CLIENT_ID`     | GitHub OAuth client ID.                                 |
| `GITHUB_CLIENT_SECRET` | GitHub OAuth client secret.                             |


Optionale Integrationen erfordern möglicherweise zusätzliche Variablen. Überprüfen Sie `.env.example` und die Anwendungseinstellungen, bevor Sie Dienste wie AI, E-Mail, Beobachtung oder GitHub App Webhoks aktivieren.

## GitHub OAuh einrichten

Erstellen Sie eine GitHub OAuth-Anwendung und setzen Sie ihre Autorisierungs-Callback-URL auf `<BETTER_AUTH_URL>/api/auth/callback/github`, ersetzt `<BETTER_AUTH_URL>` mit den tatsächlichen Ursprung Ihres Einsatzes. Zum Beispiel:

```text
https://cms.example.com/api/auth/callback/github
```

Legen Sie die Client-ID und das Client-Geheimnis der App als `GITHUB_CLIENT_ID` und `GITHUB_CLIENT_SECRET` in Ihrer Bereitstellungsumgebung fest.

## Lokal ausführen

Abhängigkeiten installieren und den Entwicklungsserver starten:

```bash
bun install
bun run dev
```

Geben Sie die benötigten Variablen in Ihrer lokalen Umgebung an. Verwenden Sie eine lokale PostgreSQL Datenbank und eine absolute lokale Herkunft wie `http://localhost:5173` für `BETTER_AUTH_URL`.

## Bauen und Deploy

Erstellen Sie eine Produktions-Build mit:

```bash
bun run build
```

Deploy with the adapter and runtime supported by your host. Das Repository enthält Vercel Konfiguration in `Vercel. son`; auf Vercel, verbinden Sie das Repository, legen Sie die erforderlichen Umgebungsvariablen für jede Umgebung fest und verteilen Sie das Projekt. Für einen anderen Host bestätigen Sie, dass der SvelteKit-Adapter konfiguriert ist und die von LightCMS verwendeten Laufzeit-APIs unterstützt.

Vergewissern Sie sich, dass die Seite HTTPS lädt und die Anmeldung von GitHub zu Ihrer Website zurückgeschickt wird und das CMS kann sich mit der konfigurierten Datenbank und der GitHub Integration verbinden.

## Produktionssicherheit

- Verwenden Sie eine einzigartige, hochentropische `BETTER_AUTH_SECRET` und beschränken Sie den Zugriff darauf.
- Datenbank und OAuth Zugangsdaten serverseitig belassen; nicht durch öffentliche Umgebungsvariablen ausblenden.
- Verwenden Sie HTTPS in der Produktion und setzen Sie `BETTER_AUTH_URL` auf den kanonischen Ursprung.
- Konfigurieren Sie Datenbank-Backups und Zugriffskontrollen über Ihren Datenbankanbieter.
