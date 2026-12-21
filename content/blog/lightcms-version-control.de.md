---
title: Entwürfe, Revisionen und Rollbacks in einem Git-basierten CMS
description: Wie Git-basierte Workflows mit Entwürfen, Commit-Chronik, Pull-Review-Prüfung und Rollbacks für statische Website-Veröffentlichung umgehen.
date: 2026-10-16T09:40:00Z
draft: falsch
tags:
  - hellcms
  - git
  - workflow
  - kollaborieren
isCJKLanguage: falsch
slug: lightcms-Versionskontrolle
keywords:
  - git basierte cms
  - git cms
  - git cms Workflow
  - git cms Versionskontrolle
---

Ein Git-basiertes CMS kann Entwürfe, Revisionen bearbeiten und Rollbacks, indem Inhalte als Dateien in einem Repository gespeichert werden und Git History als Audit Trail verwendet wird. Der praktische Wert ist einfach: Sie können Arbeiten speichern, ohne sie zu veröffentlichen, die Änderungen zu überprüfen und eine fehlerhafte Bearbeitung rückgängig zu machen, ohne eine komplette Datenbank wiederherzustellen.

## Entwürfe als Datei-Status

In vielen statischen Arbeitsabläufen wird ein Entwurf durch Vorlagen wie z.B. `Entwurf repräsentiert: true`. Die Datei kann im Projektarchiv existieren, während der statische Site-Generator sie während der Produktions-Builds überspringt.

```yaml
---
Titel: "Beitragsentwurf "
Datum: 2026-10-16T09:40:00Z
Entwurf: true
---
```

Dieser Ansatz hält den Entwurf des Staates inhaltlich nahe. Der Handel ist sichtbar: Jeder mit Zugriff auf das Projektarchiv kann den Entwurf sehen, auch wenn die öffentliche Seite es nicht rendert.

## Revisionen durch Commits

Jede gespeicherte oder veröffentlichte Änderung kann ein Git-Commit erstellen. Dies gibt Ihnen einen lesbaren Verlauf für Markdown-Dateien, einschließlich Diffs, Autor-Metadaten und Zeitstempel.

| Benötigt                            | Git-basierter Workflow                                 | handeln aus                                                |
|:----------------------------------- |:------------------------------------------------------ |:---------------------------------------------------------- |
| Änderungen ansehen                  | `Git Diff` oder Pull-Request-Diff                      | Erfordert das Löschen von Commit-Nachrichten nützlich sein |
| Auditverlauf                        | Commit-Log und Schuld                                  | Repository-Zugriffsmodell steuert wer es inspizieren kann  |
| Inhalt wiederherstellen             | Commit zurücksetzen oder Dateiversion wiederherstellen | Rückgängig kann Konfliktlösung erfordern                   |
| Vor der Veröffentlichung überprüfen | Branch und Pull-Request                                | Fügt Prozess-Overhead für kleine Bearbeitungen hinzu       |

Für Teams bieten Pull-Requests ein redaktionelles Review-Tor. Für Solo-Autoren können direkte Commits zu einem Hauptzweig schneller sein, aber sie entfernen den Überprüfungsschritt.

## Rollback als normale Git-Operation

Wenn ein veröffentlichter Beitrag einen Fehler aufweist, erlaubt Git es Ihnen, die Überträge, die ihn einführten, zurückzusetzen oder eine frühere Version der Datei wiederherzustellen. Nachdem die Korrektur übergeben wurde, baut Ihre CI/CD Pipeline die Seite neu und stellt sie zur Verfügung.

Ein Datei-Rollback ist enger als eine Datenbankwiederherstellung. Es kann einen Beitrag rückgängig machen, während andere Änderungen der letzten Zeit intakt bleiben.

## Workflow auswählen

Verwenden Sie direkte Commits, wenn die Geschwindigkeit wichtig ist und das Risiko eines Fehlers gering ist. Verwenden Sie Zweige und Pull-Requests, wenn Inhalte überprüft, legale Genehmigung oder koordiniertes Release-Timing benötigen. Der beste Workflow ist der leichteste Workflow, der Ihrem Team immer noch die Review- und Recovery-Steuerung gibt, die es benötigt.

Weitere Informationen hierzu finden Sie unter [The LightCMS Editor Tour](/blog/lightcms-editor-tour/) und \[Was ist ein Git basiertes CMS?\](/blog/Git based-cms-explained/).
