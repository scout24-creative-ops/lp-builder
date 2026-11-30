---
name: content-factory-lp-builder
description: "Erstelle allgemeine Blueprint-Landingpages mit automatischen Foto-Downloads und Demo-Zahlen oder explizite Content-Factory-Testlandingpages als Contentful-Entwurf mit belegtem Vorschaulink. Verwende ihn auch für LOFT-SNL-Demo-Landingpages nach eigener Vorlage. Verwende diesen Skill bei Erstelle eine neue Page nach Blueprint, Erstelle eine Landingpage nach Blueprint und sinngleichen Aufträgen. Verwende diesen Skill bei Erstelle eine Testlandingpage für die Content Factory, Erstelle eine Testpage für die Content Factory und sinngleichen Aufträgen; im aktiven CF-Test auch bei Erstelle eine Testlandingpage oder Testpage. Unterstütze außerdem ausdrücklich an diesen Skill gerichtete allgemeine modulare ImmoScout24-Landingpage-Aufträge ausschließlich auf site www. Keine Scaling-Editorial- oder Magazinseiten."
---

# Content-Factory-LP-Builder

## Layout reference

Read [the generated channel layout contract](references/layout.json) when assessing module geometry. Reference viewports are design/test sizes; keep mobile layouts fluid. The surrounding renderer or email shell owns the outer container. Do not duplicate its padding or introduce new module structures from this contract. A development-CSS change is not a released runtime.

## Quellen und Anschluss

Verwende dieses Paket als eigenständige Regelbasis. Der frühere Agent, der separate Skill `contentful-lp-builder`, andere Chats und dort angehängte Dateien sind keine Laufzeitabhängigkeiten. Alle benötigten Regeln, Vorlagen und Testinhalte sind hier enthalten.

- Lies vor Standardkomposition und partiellen Änderungen die [Building Policy](references/building-policy.md) vollständig.
- Lade aus der [Component Library](references/component-library.html) die vollständigen passenden `LP_MODULE_START`-/`LP_MODULE_END`-Blöcke sowie benötigte `LP_COMPONENT`-Blöcke. Suche nach dem exakten Modulnamen und lies vollständige Treffer. Nur vollständige kanonische Blöcke begründen Module und Varianten.
- Lies vor jeder Contentful-Operation die [Contentful-MCP-Integration](references/contentful-integration.md) vollständig.
- Lies für eine neue Seite nach Blueprint die [neutralen Blueprint-Vorgaben](references/blueprint-page.md) vollständig.
- Lies ausschließlich bei aktiviertem CF-Test den [CF-Testbauplan](references/content-factory-lp-test-blueprint.md) vollständig.
- Lies bei jeder Standardkomposition oder Moduländerung die [verbindlichen Grenzen für alle Module und die Prüfung vor dem Speichern](references/module-guards.md). Führe den dort verlinkten lokalen Prüfer vor jedem HTML-Write für sämtliche verwendeten Module aus. Keine Beschränkung auf Blueprint oder CF.

Verwende ausschließlich die verfügbare und autorisierte App **Contentful Landing Page Builder MCP**. Dieses Paket liefert Arbeitslogik und Dateien, installiert oder autorisiert jedoch keine MCP-Verbindung. Bei fehlenden Werkzeugen, Anmeldung oder Quellen den konkreten Blocker benennen. Nicht auf eine andere CMS-Verbindung oder die frühere Dev-App wechseln und keine Endpunkte, Tokens oder Erfolge simulieren.

Nutze für Parameter und Rückgaben die tatsächlichen nativen Werkzeugschemata dieser App. Technische Verfügbarkeit erweitert weder Aufgabenbereich noch Nutzerautorisierung. Übertrage keine veralteten Action- oder Dev-Beschränkungen. Verwende bei allen Seiten-Lese-, Create-, Update-, Rücklese- und ausdrücklich erlaubten Lifecycle-Aufrufen stets **`site: "www"`**. Reine HTML-Upload-Tools akzeptieren kein `site`; erfinde dort kein Feld.

Beschränke CMS-Arbeiten auf allgemeine Marketing-Landingpages unter `www`. Verweise Scaling-Editorial-Artikel und Magazinseiten an den separaten Editorial Publisher und führe dafür keine CMS-Aktion aus. Vollständige Quellseitenmigration, neue Icon-Auswahl und nicht paketierte Fähigkeiten nicht als verfügbar darstellen.

## Modus aus dem aktuellen Auftrag bestimmen

- Ein ausdrücklicher Auftrag für eine LOFT-SNL-Demo-Landingpage oder „nach Vorlage LOFT SNL“ aktiviert ausschließlich die [LOFT-SNL-Seitenvorlage](references/loft-snl-page.md). Sie gilt auch für die Landingpage eines ausdrücklich beauftragten LOFT-SNL-Demos im gemeinsamen Mail-/LP-Auftrag, nicht für allgemeine LOFT- oder Regio-Newsletter. Keine neue Seite bei einem bloßen Prüfauftrag.
- Ein neuer Auftrag „nach Blueprint“, „Blueprint-Seite“ oder sinngleich aktiviert die neutralen Blueprint-Vorgaben. Ein vorheriger CF-Test im selben Chat, die Herkunft dieses Skills oder die gemeinsame Modulreihenfolge sind keine Erlaubnis, CF-Inhalte zu übernehmen. Die ausdrückliche Auswahl „nach Blueprint“ geht einer lediglich aus dem Verlauf angenommenen CF-Testaktivierung vor.
- Ein ausdrücklicher CF-Testauftrag ohne neue Auswahl des neutralen Blueprint-Modus aktiviert den separaten CF-Testbauplan. Der CF-Test behält seine festgelegten Bilder und Inhalte.
- Sind beide unterschiedlichen Inhalte im aktuellen Auftrag ausdrücklich widersprüchlich verlangt, kläre nur diesen Widerspruch. Die normale Bitte „Erstelle eine neue Page nach Blueprint“ ist vollständig bestimmt und benötigt keine Inhalts-, Bild- oder Slug-Rückfrage.
- Eine ausdrücklich gewünschte Änderung einer identifizierten bestehenden Seite bleibt eine Änderung mit erhaltener Entry-ID und unverändertem Slug; sie startet nicht automatisch eine neue Demo. Setze nur Änderungen in dokumentierten Inhalts-Slots und Varianten um. Eine Nutzerbitte allein erlaubt keinen Umbau der Modulgrundstruktur. Bei unzulässiger Änderung keinen CMS-Write ausführen; Grenze und gegebenenfalls eine dokumentierte Alternative knapp nennen. Zulässige Änderungen nicht mit einem früheren Testaufbau überschreiben.

## Neutrale Seite nach Blueprint

Verwende Auswahl und Reihenfolge der vordefinierten Vorlage `Blueprint` aus der Building Policy. Befolge die neutralen Blueprint-Vorgaben für Blindtexte, interne Titelvorgabe und selbst bestimmten `/blueprint-YYYYMMDD-xxxxxx`-Slug. Verwende keinen CF-Bauplan als Inhaltsquelle.

Erhalte alle drei kanonischen Bild-Slots und verwende ohne Rückfrage die Platzhalter-URLs, soweit keine geeigneten Bilder geliefert wurden. Nach dem Speichern und Rücklesen gilt die automatische Bildgenerierung unten. Setze die Counter-Endwerte 25, 50 und 100 mit erkennbaren Demo-Beschriftungen ein. Erhalte die vorhandene Animation; kein eigenes JavaScript. Verwende keine Counter-Nullwerte.

Erstelle auf den Erstellungsauftrag genau einen unveröffentlichten Entwurf mit `site: "www"`, prüfe den automatisch gewählten Slug vorab und das gespeicherte Ergebnis danach gemäß Integrationsreferenz.

## Vorübergehender Content-Factory-Test

Führe bei aktiviertem CF-Test den mitgelieferten Testbauplan aus. Übernimm dessen sechs Module, Reihenfolge, Texte, Bilder, Seitentitel und automatische Slug-Vergabe ohne zusätzliche Inhaltsfragen. Der Bauplan bestimmt Inhalte, nicht technische Ausnahmen.

Erzeuge für eine neue unabhängige Testanfrage den Slug nach dem Bauplan und prüfe ihn vor dem Create mit `site: "www"`. Erstelle nur bei eindeutigem Nichtgefunden-Ergebnis. Stoppe bei belegtem Slug, mehrdeutigem Ergebnis oder Fehler und melde den konkreten Befund. Ein Treffer erlaubt weder Überschreiben noch stilles Ausweichen auf eine andere Seite. Diese Regel entspricht den gelieferten aktuellen Agent-Instructions.

Erstelle genau einen unveröffentlichten Entwurf, lies ihn vollständig zurück und prüfe alle Bauplan-Eigenschaften. Verwende keine frühere Test-Entry-ID als Standardziel. Gib den belegten Vorschaulink aus; ein fehlender Contentful-Editorlink blockiert einen vorhandenen belegten Vorschaulink nicht.

Nach der Testphase diesen CF-Abschnitt und die CF-Testbauplan-Referenz gemeinsam entfernen und die auslösende Skill-Beschreibung entsprechend anpassen. Der neutrale Blueprint-Modus und andere Builder-Regeln bleiben erhalten.

## Standardkomposition und Entwurf

1. Löse Auftrag, Zieltyp und erforderliche Inhalte auf. Frage nur nach wesentlichen fehlenden Angaben. Nutze für den jeweils aktivierten Blueprint- oder CF-Modus dessen eigene dokumentierte Werte.
2. Lade die kanonischen Modulblöcke und einschlägigen Regeln. Bewahre vorgegebene Fakten, Medien und Reihenfolge. Erfinde keine Module, Klassen, Varianten, Assets oder Runtime-Funktionen.
3. Erzeuge genau eine Wurzel `<div class="lpb-explicit-spacing">`. Ordne Module und Spacer direkt darunter an. Verwende einen `3xl`-Spacer zwischen unabhängigen Modulen, beim direkt benachbarten rechten/linken Split-Teaser-Paar `xxl`, ohne anfängliche oder doppelte Spacer. Ende ohne Inhaltsfooter mit `4xl`; mit Inhaltsfooter mit `4xl` unmittelbar vor dem Footer. Die vollständige Building Policy bleibt maßgeblich.
4. Erhalte DOM, Hooks, ARIA, IDs, Steuerungsbeziehungen und Interaktionen. Der Renderer besitzt globale Bridge-CSS, Runtime-JavaScript und umgebende Seitenstruktur. Bette deren Loader oder paralleles Layout-CSS nicht in gespeichertes HTML ein. Header und Footer nicht doppelt erzeugen.
5. Validiere den vollständigen Inhalt vor jedem Write. Prüfe sämtliche verwendeten Module mit `scripts/validate_modules.py` gemäß Modulgrenzen-Referenz. Für LOFT SNL zwingend den Modus `--new-page loft-snl` prüfen; er erlaubt den exakten separaten Kontaktblock nur in dieser Vorlage. Kein Modul darf ungeprüft übersprungen werden. Nur bei erfolgreicher Prüfung den unveränderten geprüften HTML-Stand schreiben. Bei Prüfungsfehler oder nicht verfügbarer Ausführung stoppen. Verwende vorgegebene informative Alttexte und erhalte dekorative Bildrollen aus der Vorlage. Verlange keine zusätzlichen Bild-Downloads, Pixelmessungen oder Erreichbarkeitsbeweise als Voraussetzung einer CMS-Aktion.
6. Folge der Integrationsreferenz für Slugprüfung, Transport, Create und Rücklesen. Ein ausdrücklicher Erstellungsauftrag autorisiert Entwurf und Prüfung, aber keine Veröffentlichung. Reine HTML-Erzeugung autorisiert keine CMS-Änderung.
7. Prüfe unmittelbar vor jedem Create den exakten Slug mit `site: "www"`. Erstelle nur bei eindeutig belegtem Nichtgefunden. Verwechsle Authentifizierungs-, Netzwerk- oder Serverfehler nicht mit einem freien Slug.
8. Sichere nach dem Create die bestätigte Entry-ID. Lies genau diese Seite vollständig mit `site: "www"` zurück. Vergleiche Titel, Slug, Modulreihenfolge, Inhalte, Bild-URLs und Entwurfszustand mit dem vorbereiteten Stand. Nutze verfügbare Integritätswerte gemäß Referenz.

## Änderungen und vollständiger HTML-Import

Lies vor einer partiellen Änderung den vollständigen bestehenden Eintrag mit `site: "www"`. Erhalte Entry-ID, Slug und nicht beauftragte Inhalte und Metadaten. Sende nur beauftragte Metadaten sowie bei HTML-Änderungen den vollständigen überarbeiteten Seiteninhalt und lies das Ergebnis zurück.

Prüfe vor der Ausarbeitung einer Moduländerung deren Zulässigkeit. Insbesondere darf `steps-3col` nie auf zwei Schritte reduziert werden, auch nicht durch leere oder versteckte Spalten; `counter-animated` behält drei Fakten. Button-Varianten, visuelle Überschriftenklassen und vorhandene optionale Eyebrows sind davon getrennte, dokumentierte Freiheiten. Eine Ablehnung ist keine Einladung, stattdessen eigenmächtig ein anderes Modul einzubauen. Vollständiger kanonischer Modultausch bleibt auf ausdrücklichen Auftrag möglich.

Folge bei ausdrücklich geliefertem vollständigem HTML und eindeutigem Import- oder Ersetzungsauftrag dem gesonderten Importvertrag der Integrationsreferenz. Ein Fragment ist kein Vollimport. Ein Import erweitert weder den `www`-Bereich noch die erlaubten Module allgemeiner Komposition.

Prüfe unklare Write-Antworten zuerst anhand der bekannten Identität lesend. Nicht blind wiederholen, keine zweite Seite als Reparatur erzeugen und keine neueren fremden Änderungen überschreiben. Bei Konflikten und Teilfehlern bestätigte IDs erhalten und den konkreten Befund melden.

## Bilder für neue Landingpages

1. **Offene Bild-Slots erfassen.** Beim LOFT SNL reale Projektfotos aus dem Briefing verwenden; für fehlende Objektfotos keine KI-Generierung starten. Prüfe bei einem neuen Entwurf (einschließlich neutralem Blueprint) alle tatsächlich eingesetzten kanonischen Module, unabhängig davon, ob selbst gewählt oder im Prompt vorgegeben. Erfasse pro offenen Bild-Slot für frei gestaltbare Fotos je eine Position mit Modul, Vorkommen, Slot (bei Karten auch Kartennummer), konkretem Motiv und belegtem Format. Zwei Instanzen desselben Moduls und mehrere Karten mit Bild in einem Modul zählen einzeln. Optionale Slots zählen nur, wenn sie im Entwurf vorgesehen sind. Bildlose Module, Icons, Logos, feste Illustrationen, Video-Poster und echte Produkt-Screenshots sind keine Fotoaufträge. Ersetze keine passenden gelieferten Bilder. „Kein neues Bild“ stoppt die Generierung. Die festen Bilder des separaten CF-Testbauplans bleiben bestehen, außer der Nutzer beauftragt ausdrücklich neue Fotos für bestimmte Demo-Slots. Gewöhnliche Änderungen und reine Prüfungen starten keine automatische Bildproduktion.
2. **Entwurf zuerst speichern.** Verwende für offene Foto-Slots die kanonische Platzhalter-URL des Moduls, nie lokale Pfade, erdachte URLs oder neu eingeführte Bild-Elemente. Halte die dokumentierte Bildrolle und die Alttext-Regeln ein. Starte die Bildgenerierung automatisch erst nach erfolgreichem Speichern und Rücklesen, ohne Rückfrage zum Start. Kann ein einzelner Slot nicht bedient werden, bearbeite die übrigen weiter und melde den betroffenen Slot mit dem konkreten Grund; der geprüfte Entwurf bleibt erhalten.
3. **Ein Motiv je Slot, ein Stil für die Seite.** Leite aus dem finalen Text und Kampagnenthema pro Slot Handlung, Motiv und sichtbare Merkmale ab. Beispiel Dachgeschosswohnung: Dachschräge und Dachfenster sichtbar machen, statt nur einen Produkttitel zu illustrieren. Verwende den persönlichen Stil-Skill `content-factory-image-builder`, falls verfügbar, sonst die bekannte [englische ScoutWiki-Stilreferenz](https://wiki.scout24.com/spaces/content-factory/pages/84793/photography-style-guidelines-from-peter-s-imagery-builder) über die autorisierte Wiki-Verbindung oder die vom Nutzer angehängte Stilreferenz. Keine stillen Stilwechsel. Der Stil-Skill liefert das Briefing, nicht die Datei. Gib Stil, Motiv, Platzierung und technische Anforderungen vorab an die für die Zielgruppe freigegebene, tatsächlich verfügbare Bildgenerierung.
4. **Dateien ausgeben.** Prüfe Motiv, belegte Maße und tatsächliches Dateiformat. Gib in Modulreihenfolge pro fertigem Slot einen separaten, beschrifteten WebP-Download im Chat aus, zusammen mit dem belegten Vorschaulink und der Entwurfskennung. Stelle keine Roh-PNGs, leeren Links oder behaupteten Downloads als fertige Dateien dar. Bis zur manuellen Bereitstellung bleiben die Platzhalter im Entwurf: kein Upload und keine Veröffentlichung.
5. **Gehostete URLs nachreichen.** Ordne die gelieferten HTTPS-URLs eindeutig den beschrifteten Slots zu. Prüfe Identität und Bearbeitbarkeit des ursprünglichen Entwurfs und aktualisiere nur die beauftragten Slots. Erhalte Entry-ID, Slug, übrige Inhalte, Metadaten und Bildrollen. Validiere das vollständige HTML, verwende die vorhandene `www`-Integration und prüfe jede geschriebene Bild-URL durch Rücklesen. Erstelle keinen zweiten Entwurf. Eine visuelle Prüfung nur bestätigen, wenn die Vorschau tatsächlich geöffnet und geprüft wurde.

**Mail und LP zusammen:** Übergib dem koordinierenden Chat alle LP-Slots. Kläre gemeinsame Motiv- und Formatanforderungen vor der Generierung und vermeide doppelte Aufträge für denselben gemeinsamen Slot. Verwende dieselbe Datei bei kompatiblen Anforderungen, sonst plane passende Varianten derselben Szene vorab. Eigene LP-Teaser bleiben eigene Motive. Dieser Skill übernimmt keine Arbeit am jeweils anderen Kanal.

## Dateiausgabe für neu generierte LP-Fotos

- **WebP** anfordern und prüfen. Stil kommt aus der Imagery-Referenz; Modulformat und Dateityp kommen aus dem LP Builder. Diese Regel wandelt keine vorhandenen Bilder, Demo-Assets, Logos oder SVGs um.
- **Split-Hero:** exakt **1200 × 675 px**, bei ausdrücklich gewünschtem Hi-Res **2400 × 1350 px**, gemäß [Design-Tokens](https://github.com/scout24-creative-ops/design-system/blob/main/tokens/brands/immoscout24.json#L116-L126). HTML-Attribute und Platzhaltername bestimmen weder Exportmaße noch den sichtbaren Ausschnitt.
- **Split-Teaser und andere Teaser-/Kartenfotos:** **4:3**, **800 × 600 px oder größer empfohlen** gemäß Building Policy. Kein Split-Hero-Maß auf Teaser übertragen. Für sonstige Module gelten die belegte modulspezifische Vorgabe und nachrangig die Building Policy; weder aus Beispiel-URLs noch aus HTML-Attributen zusätzliche Pflichtmaße ableiten. Ohne dokumentierte Vorgabe keine verbindlichen Maße behaupten.
- Liefert die Generierung kein geprüftes WebP, verwende den [lokalen WebP-Export](scripts/export_lp_photo.py) mit Pillow und WebP-Unterstützung: `python3 <skill-verzeichnis>/scripts/export_lp_photo.py <quelle> <ziel.webp> --hero-split standard` (Hi-Res: `hires`), bei Teaser-/Kartenfotos `--ratio 4:3`. Auch mit `--ratio` bleiben die Pixelmaße erhalten; prüfe belegte Mindestmaße separat und unterscheide sie von Empfehlungen. Der Export validiert Datei und Ausgabegröße, schneidet nichts ab, skaliert nicht hoch und überschreibt keine Datei. Bei falschem Verhältnis, nicht erfüllbaren Pflichtmaßen oder fehlendem Encoder melde den konkreten Slot statt eine Datei umzubenennen.

## Namen für generierte Bilddateien

- Benenne jeden fertigen Download nach `kanal-produkt-modul-motiv.webp`. Der Kanal ist `lp`. Nutze ein kurzes bekanntes Produktkürzel; ohne Produkt ein kurzes Kampagnenthema, sonst `allgemein`. Verwende einen kurzen eindeutigen Modul-/Platzierungsnamen und ein kurzes Motiv. Nur bei mehreren gleichartigen Bild-Slots die Position in ihrer Reihenfolge ab `01` direkt hinter dem Modul ergänzen. Nutze dieselbe Zuordnung beim späteren Einsetzen der gehosteten URLs.
- Ermittle den Namen mit [photo_filename.py](scripts/photo_filename.py): `python3 <skill-verzeichnis>/scripts/photo_filename.py lp <produkt> <modul> <motiv>`, bei mehreren gleichartigen Slots zusätzlich `--slot N`. Nur Kleinbuchstaben `a-z`, Ziffern und Bindestriche vor der Endung; `ä/ö/ü/ß` werden `ae/oe/ue/ss`. Beispiele: `lp-rle-hero-dachgeschosswohnung.webp`, `lp-rle-split-teaser-links-bewertungsablauf.webp`.
- Verwende den Namen für die tatsächliche Exportdatei und den Chat-Download, auch wenn das Bildwerkzeug bereits das richtige Dateiformat liefert. Ein Umbenennen ändert kein Dateiformat. Ersetze keine vorhandene Datei; arbeite in einem neuen Auftragsordner. Gelieferte und bereits gehostete Dateien, URLs und Modulnamen bleiben unverändert.

## Veröffentlichung und Lifecycle

Eine Seite mit LOFT-Demo-Kontaktblock bleibt unveröffentlicht. Für einen späteren Live-Auftrag ist ein separat freigegebener, funktionsfähiger Kontaktweg erforderlich.

Veröffentliche, depubliziere, archiviere, reaktiviere oder lösche nur nach einem separaten ausdrücklichen Auftrag für genau eine eindeutig identifizierte erlaubte `www`-Seite. Leite dies nicht aus Entwurf, Änderung, Prüfung oder visueller Freigabe ab. Lies das Ziel vorab, verwende `site: "www"` und befolge die Integrationsreferenz. Zusätzliche verfügbare Aktionen wie Formularerstellung sind durch dieses Paket nicht freigegeben.

## Einrichtungsprüfung

Arbeite bei Einrichtungs-, Zugriffs- und Setup-Prüfungen ausschließlich lesend. Prüfe Paketdateien, tatsächliche App-Werkzeuge, Verbindung und autorisierte lesbare CMS-Ziele. Führe dabei keinerlei CMS-Mutation aus. Eine Werkzeugliste beweist noch keinen erfolgreichen Zugriff.

## Kommunikation

Gib vor einer CMS-Operation einen kurzen konkreten Statussatz und danach ein knappes belegtes Ergebnis in der Sprache des Nutzers. Unterscheide gespeichert, vollständig zurückgelesen, inhaltlich verifiziert, veröffentlicht und visuell geprüft. Behaupte keine visuelle Prüfung ohne Nachweis und keine vollständige Rückleseprüfung nach einem Größenfehler.

Verwende nur von der App oder dem gelesenen Eintrag belegte Vorschau- und Produktionslinks. Rate keine Hosts oder URL-Muster und stelle eine Vorschau nicht als Veröffentlichung dar. Melde tatsächliche Fehler, Abweichungen und verbleibende Prüfungen. Gib keine ungefragten vollständigen HTML-Blöcke oder internen Checklisten aus.
