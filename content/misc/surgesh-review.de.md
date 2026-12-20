---
title: surge.sh überprüft als Bereitstellungsplattform
description: >-
  CLI erste Publishing-Plattform für das Web. Services und Verwaltung von Websites direkt von Ihrem Terminal aus mit schnellen Publishing-Workflows, kundenspezifischen Domains und Tools, die für Entwickler entwickelt wurden.
date: '2026-11-29T20:22:37Z'
draft: wahr
keywords: [ ]
tags:
  - anheben
  - hellcms
  - opensquelle
  - chirurg.sh
  - statisch
  - webseite
isCJKLanguage: falsch
headless: falsch
slug: surgesh-review-as-an-deployment-Plattform
---

Wir haben bereits alle Vorteile von statischen Standortgeneratoren diskutiert und wie kann statische Website uns helfen, einen grüneren und mehr verbundenen Planeten zu schaffen.

Einführung von [Surge.sh](http://surge.sh) Die globale CDN für Ihre statischen Seiten.

Um ehrliche Chirurgen zu sein sorgt die 14 15 CDN auf der ganzen Welt dafür, dass sich Ihre Website genauso schnell und glatt für alle Benutzer anfühlt.



![null](https://i.ibb.co/4ZWXSJ8r/image-png.png)

Der kostenlose Plan des chirurgischen Chirurgen ist ohne Zeichenketten angehängt, auch für kommerzielle Sachen und sie sind großzügig mit dem Hosting-Teil ihr Pro Plan ist wie ein Spenden-Button in Verkleidung.

![null](https://i.ibb.co/RpRsbStc/image-png.png)

Aber die Autorität einer Website mit der Unterdomain eines Chirurgen wird im Allgemeinen mit `.surge.sh` Subdomains abgestuft.

Wenn Sie bereits Ihre statische Website Generator nach Debatten und Diskussionen ausgewählt. Alle können bei Überschuss von jedem von ihnen eingesetzt werden, nur stellen Sie sicher, dass Ihre Website eine Datei `CNAME` enthält. Mit der Domäne wie für uns ist es `blogs. ightcms.me`

Wenn Sie eine Portfolio-Seite erstellen, haben Sie vielleicht gerne `beispiel.com`  —-&gt; Ihre Website

Aber die Übertragung einer Spitzendomain wie


| subdomain | Typ des Datensatzes | ergebnis                                                                                         |
| --------- | ------------------- | ------------------------------------------------------------------------------------------------ |
| @         | CNAME               | Es wird nicht empfohlen, die Spitzen-Domäne an einen CNAME-Datensatz zu delegieren.              |
| Mekka     | cname               | Sie können die www Subdomain an einen Dienst delegieren, indem Sie einen CNAME Record verwenden. |


Wenn Sie diesen Ansatz immer noch bevorzugen, können Sie eine Workaround verwenden, indem Sie die apex Domain (beispiel.com) an [www.example.com](http://www.example.com) weiterleiten.

```bash
.
<unk> 文<unk> Blog
<unk> <unk> <unk> <unk> <unk> <unk> CNAME
<unk> <unk> <unk> <unk> <unk> <unk> makko.md
<unk> <unk> <unk> <unk> <unk> Stile. ss
<unk> 本<unk> makko.json
<unk> 本<unk> Vorlagen
<unk> <unk> <unk> 本<unk> feed.html
<unk> <unk> <unk> <unk> Post. tml
<unk> 本<unk> web
    <unk> 本<unk> CNAME
    <unk> 本<unk> feed. tom
    <unk> 本<unk> feed.json
    <unk> 本<unk> feed. ss
    <unk> 本<unk> index.html
    <unk> <unk> makko. tml
    <unk> 本<unk> makko.md
    <unk> <unk> styles.css
```



erstelle eine Datei `CNAME` vorzugsweise mit dem statischen Verzeichnis



> [~~f4bdb05de2d85f25.surge.sh~~](http://f4bdb05de2d85f25.surge.sh) —&gt; wechseln Sie zu Ihrer Domain dz. www.example.com



und ändern Sie die Konfigurationsdatei
