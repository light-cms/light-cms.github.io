---
title: Erste Schritte mit LightCMS
description: >-
  Erfahren Sie, wie Sie mit LightCMS beginnen, verbinden Sie Ihren GitHub-Account und beginnen Sie mit dem Schreiben mit einem statischen Site-Generator.
date: "2026-11-22T11:47:03Z"
taxonomies:
  tags:
    - hellcms
    - git
    - github
    - statische Seiten
draft: falsch
---

[LightCMS](https://lightcms.me) ist ein git basiertes Content Management System (cms) für statische Sites.

Bearbeiten Sie Markdown Dateien mit Frontmatter Schema direkt in Ihrem Browser, dann übertragen Sie die Änderungen an GitHub. Ihre vorhandene Build- und Deployment-Pipeline wird den Rest automatisch verwalten.

### Bevor Sie beginnen

Was Sie brauchen, um loszulegen:

- A GitHub account.
- Eine Pipeline für die Bereitstellung statischer Standorte wie GitHub Actions, Cloudflare Seiten, Netzwerk oder Vercel.
- Lightcms Bot installiert in die statische Site Repo.

### Schritte einrichten

1. Melden Sie sich mit einem Anbieter LightCMS Support an.
2. Geben Sie [LightCMS](https://lightcms.me) Zugriff auf das Repository, das Ihre Inhalte enthält.
3. Wählen Sie aus, wo Ihre Beiträge, Seiten und Assets leben.
4. Erstellen oder bearbeiten Sie einen Beitrag, einschließlich der Frontmatter Ihrer Website-Generator.
5. Veröffentlichen Sie die Änderung, überprüfen Sie dann, ob Ihre CI/CD-Pipeline gebaut und die Seite bereitstellt.

## Was nach dem Setup überprüft werden soll

| Prüfen             | Erwartetes Ergebnis                                                     |
|:------------------ |:----------------------------------------------------------------------- |
| Inhaltspfad        | LightCMS liest und schreibt die richtigen Markdown-Dateien              |
| Front Materie      | Erforderliche Felder stimmen mit Ihrem SSG-Theme/Ihren Vorlagen überein |
| Assets             | Bilder hochladen in das erwartete static/media Verzeichnis              |
| Pipeline verteilen | Ein Commit löst eine erfolgreiche Site-Erstellung aus                   |
| Entwurfsverhalten  | Entwürfe von Posts verhalten sich wie erwartet in Ihrem SSG             |
