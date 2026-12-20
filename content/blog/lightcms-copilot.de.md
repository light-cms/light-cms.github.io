---
title: LightCMS Kopieren Sie den Assistenten im Editor
description: LightCMS Copilot hilft Ihnen, Inhalte zu skizzieren, neu zu schreiben und zu polieren, während Sie den Überblick behalten und in menschlichen Händen veröffentlichen.
date: 2026-10-16T09:20:00.000Z
draft: falsch
tags:
  - hellcms
  - ai
  - schreiben
  - workflow
  - cms
  - opensquelle
slug: lightcms-copilot
---

LightCMS enthält einen KI-Kopilot für spezifische Schreibaufgaben im Editor, wie zum Beispiel Umrissen, Überschreiben, Erweitern oder Fixieren der Grammatik. Sie unterstützt den Entwurf des Autors und nicht die redaktionelle Beurteilung oder sachliche Überprüfung.

## Was der Copilot ist nützlich für

| Aufgabe       | Nützliche Eingabe                          | Menschliche Überprüfung erforderlich                           |
|:------------- |:------------------------------------------ |:-------------------------------------------------------------- |
| Umriss        | Ein Thema, Publikum und zentraler Anspruch | Struktur mit dem aktuellen Argument überprüfen                 |
| Rephrase      | Ein Absatz mit klarer Bedeutung            | Ton und technische Genauigkeit überprüfen                      |
| Erweitern     | Eine kurze Notiz oder Kugelpunkt           | Entferne generische Füllung und nicht unterstützte Forderungen |
| Grammatikpass | Ein fast endgültiger Entwurf               | Bestätige die Bedeutung nicht geändert                         |

Diese Aktionen funktionieren am besten, wenn Sie einen bestimmten Text auswählen und nach einer eingeschränkten Änderung fragen. Fragen Sie ein Modell zu generieren einen vollständigen Beitrag aus einem Titel zu generieren erhöht das Risiko von allgemeinem Schreiben und sachlichen Fehlern.

## Anbieter und Datenüberlegungen

LightCMS documentation describes support for OpenAI compatible providers. Vor dem Aktivieren der KI-Funktionen, bestätigen:

1. Wo Text gesendet wird: Welcher Anbieter ausgewählte Text oder Eingabeaufforderungen empfängt.
2. How keys are stored: Whether keys are stored locally, in your instance, or with a service from another provider.
3. Was protokolliert wird: Ob Eingabeaufforderungen, Ausgänge oder Telemetrie bleiben erhalten.
4. Was ausgenommen ist: Ob Frontfrage, Geheimnisse oder unveröffentlichte Entwürfe sollten von den Eingabeaufforderungen gefiltert werden.

Geben Sie keine Zugangsdaten, persönliche Kundendaten oder unveröffentlichte vertrauliche Informationen in den Eingabeaufforderungen ein, es sei denn, Ihre Provider-Vereinbarung und die internen Richtlinien erlauben dies.

### Editorial Schutzklauseln

Die AI-Ausgabe sollte als Textentwurf behandelt werden. Überprüfen Sie technische Ansprüche, Produktverhalten, Preise, Termine und Angebote vor der Veröffentlichung. Behalten Sie die Stimme des Autors durch rewriting generierten Text, wo es klingt generisch oder übervertraut.

Der Handel ist schnell gegen Vertrauen. KI kann die Redaktionszeit verkürzen, aber eine nicht überprüfte KI-Ausgabe kann der Glaubwürdigkeit schaden. Ein Git-basierter Workflow hilft hier, da die Bearbeitungen in Diffs sichtbar bleiben und vor dem Zusammenführen oder Deploy überprüft werden können.

For related guidance, see [AI Assisted Blogging: Where AI Helps and Where It Fails](/blog/ai-assisted-blogging/) and [Voice to Text Dictation in LightCMS](/blog/lightcms-voice-to-text/).
