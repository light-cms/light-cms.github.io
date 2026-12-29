---
title: Was ist ein statischer Site-Generator?
description: >-
  Ein statischer Site-Generator kompiliert Markdown und Vorlagen in HTML, CSS und JavaScript vor dem Bereitstellen. Erfahren Sie, wie Bauarbeit, Nutzen und Trade-Offs aufgebaut werden.
date: '2026-11-16T08:58:17.908Z'
draft: falsch
keywords:
  - was ist ein statischer Seitengenerator
  - statische Site-Generator
  - ssg erklärt
  - wie statische Seiten funktionieren
  - vor gerenderte html
tags:
  - ssg
  - hellcms
  - hugo
  - Astros
  - jamstack
slug: static-site-generator
image: >-
  https://raw.githack.com/light-cms/light-cms.github.io/main/static/images/image-4cbd75.webp
---

Ein statischer Site-Generator (SSG) kompiliert Content-Dateien, Vorlagen und Assets in statischen HTML, CSS und JavaScript, bevor sie freigegeben werden. Anstatt jede Seite auf jeder Anfrage dynamisch darzustellen, erzeugt der Erstellungsschritt Dateien, die ein CDN oder Webserver direkt liefern kann.

## Wie ein statischer Seitengenerator funktioniert

```text
Inhalt (Markdown + Front-Materie)
Vorlagen und Komponenten
Assets und Konfiguration
        <unk>
        <unk>
    SSG Build
        <unk>
        <unk>
 public/ or dist/
        <unk>
        <unk> 
 <unk>
 CDN / statischer Host
```

Ein typischer statischer Site-Generator macht ein paar Dinge:

1. **Liest Inhalte:** Parsen Markdown und Frontmatter Metadaten wie Titel, Datum, Tags und Entwurfsstatus.
2. **wendet Vorlagen an:** Maps Content auf Layouts für Seiten, Listen, Taxonomien und Feeds an.
3. **generiert Ausgabe:** Schreibt HTML-Seiten, RSS-Feeds, Sitemaps und Suchindizes.
4. **kopiert Assets:** verschiebt Bilder, Schriftarten und statische Dateien in das Ausgabeverzeichnis.

## Vorteile und Handelsausfälle


| Nutzen                       | Warum es wichtig ist                                                  | Traden aus                                                      |
|:---------------------------- |:--------------------------------------------------------------------- |:--------------------------------------------------------------- |
| Schnelle Lieferung           | Vorkompilierte Dateien können aus einem CDN-Cache ausgeliefert werden | Nach jeder Änderung ist ein Build-Schritt erforderlich          |
| Kleinere Laufzeit-Oberfläche | Keine Laufzeit oder Datenbank für Seiten benötigt                     | Dynamische Funktionen benötigen APIs oder JavaScript im Browser |
| Portabilität                 | Inhalt lebt oft als einfache Markdown-Dateien                         | Template und Plugin Ökosysteme variieren je nach Generator      |


Statische Site-Generatoren funktionieren gut für Blogs, Dokumentationen und Portfolio-Sites. Sie sind weniger geeignet, wenn jede Anfrage eine personalisierte Darstellung auf dem Server oder Live-Datenbank-Abfragen benötigt.

## Häufige statische Site-Generatoren

Beliebte SSGs sind Astro, Hugo, Zola, Eleventy, Jekyl und SvelteKit im statischen Modus. Für einen Vergleich besuchen Sie bitte [Beste statische Sitegeneratoren im Jahr 2027](/blog/best-static-site-generators/).

![statische Site-Generator](https://raw.githack.com/light-cms/light-cms.github.io/main/static/images/image-4cbd75.webp)

## Wo ein Git basiertes CMS passt

Ein SSG behandelt das Rendering und ein Git basiertes CMS behandelt das Autorenmanagement, indem es Redakteuren eine Browserschnittstelle gibt, die Markdown in das Projektarchiv überträgt. Dies hält die Lieferung statisch und macht die Bearbeitung von Inhalten für Personen, die keine Entwickler sind, zugänglich. Siehe [Was ist LightCMS?](/blog/what-is-lightcms/) für ein Beispiel.

[Lernen Sie, wie Sie ein grüneres Web mit statischen Site-Generatoren bauen.](https://blogs.lightcms.me/blog/greener-web-static-sites/)
