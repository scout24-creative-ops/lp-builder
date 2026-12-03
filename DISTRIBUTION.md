# Stabile öffentliche Runtime

Das Repo enthält Entwicklungsquellen und geschützte Bestandsauslieferung.
Entwicklung unter `modules/`, `templates/`, `skill/`; vorhandene AEM-Quellen unter
`aem/`. Der aktuelle Schutzvertrag liegt in `runtime-lock.json`.

Alle zwölf Dateien unter `runtime/` behalten Pfad und Inhalt. Bestehende Seiten
laden CSS/JS direkt von `https://scout24-creative-ops.github.io/lp-builder/runtime/`.
Keine HTML-Redirects für Assets und keine automatische Übernahme der gesonderten
Contentful-Entwicklungs-Runtime. Neue inkompatible Auslieferung versionieren.

Das unveränderte `distribution-manifest.json` dokumentiert einen älteren Stand.
Zwei Contentful-Dateien weichen bereits vor dieser Bereinigung davon ab; die
heutigen Git-Blob- und SHA-256-Werte sind im Runtime-Lock erfasst. Nicht zurücksetzen.
Öffentliche Pfade unter `scout24-creative-ops/public` ebenfalls erhalten.

Contentful kann andere zentrale Renderer-Assets laden. Ein Repo-Merge ist kein
Frontend-/Contentful-/AWS-Release und ändert keine gespeicherte Seite oder
installierte GPT-/Skill-Konfiguration. Library-Veröffentlichung separat behandeln.


## Versionierter Contentful-Layout-Release

`releases/contentful/layout-v1/lpbuilder-bridge.css` ergänzt die unveränderte
Bestands-Bridge um den zentral generierten Layoutblock und die unten
beschriebene Magazin-Ergänzung. Die
vorhandenen Editorial-/Autoren-Dialog-Stile bleiben erhalten. Die ganze
Entwicklungs-Bridge ist bewusst kein Ersatz für die Bestandsauslieferung.

Erzeugen und prüfen:

```sh
python3 modules/contentful-runtime/releases/build_layout_v1.py
python3 modules/contentful-runtime/releases/build_layout_v1.py --check
node modules/contentful-runtime/checks/test_layout.cjs
```

Die Erzeugung überschreibt keinen abweichenden vorhandenen Release. Änderungen
an der gemeinsamen Layoutbasis erfordern eine neue Version. `manifest.json`
enthält Größe, SHA-256 und Herkunft.

Aktivierung in dieser Reihenfolge:

1. Release-PR reviewen und mergen; Pages-Auslieferung abwarten.
2. Die neue öffentliche CSS-Datei gegen Größe und SHA-256 aus dem Manifest prüfen.
3. Die CSS-URL im tatsächlichen Renderer gesondert reviewen und ausliefern.
   JavaScript-URL, Initialisierung und gespeicherte Seiten bleiben unverändert.
4. Auf einer echten LP die CSS-Adresse und Hero-/Inhaltskanten bei 1600 und
   392 px sowie Zwischenbreiten prüfen; anschließend die Library auf dieselbe
   ausgelieferte CSS-Version umstellen und Claude-Basisflächen abgleichen.

Ein Merge dieses Asset-PRs aktiviert die neue Version noch nicht in Contentful.
Für einen Rollback die Renderer-CSS-URL auf den bisherigen unveränderten Pfad
zurückstellen; alte oder neue Release-Dateien nicht löschen.

## Magazin-Regeln in layout-v3

`layout-v3` erweitert die geprüften Bytes von layout-v2 um genau einen
Magazin-Block aus der Entwicklungs-Bridge. Die Regeln gelten nur unter
`.lpb-editorial-ux-root`: Quellenliste, Artikel-Intro, kompakte Teaserbilder,
News-Aufmacher und vorhandene Suchen+-Banner. Allgemeine Links, normale LPs
und individuelle Medien- oder SVG-Styles bleiben unverändert.

```sh
python3 modules/contentful-runtime/releases/build_layout_v3.py --check
node modules/contentful-runtime/checks/test_magazine_style_scope.cjs
node modules/contentful-runtime/checks/test_magazine_style_browser.cjs
```

Erst das veröffentlichte Asset gegen das Manifest prüfen, dann den Renderer
gesondert umstellen. Die Sandbox-Abnahme umfasst neue und alte Artikel,
eine Übersicht sowie eine normale LP. Erst danach identische Inline-Regeln
gezielt aus Publisher-Vorlagen und Contentful-Entwürfen entfernen; keine
Artikel veröffentlichen. layout-v2, layout-v3 und `runtime/` bleiben unverändert.

### Magazin-Ergänzung an der bestehenden Bridge-URL

Die freigegebene, ausschließlich auf Magazin-Elemente begrenzte Ergänzung
wird auch an die exakt unveränderte bisherige layout-v1-Basis angehängt. Die
URL und der Renderer bleiben gleich. Die Manifest-Prüfung sichert die
bisherigen Bytes; der Scope-Test prüft den Anhang. Der bisherige Stand kann
über Git wiederhergestellt werden. Nach der Pages-Auslieferung zuerst die
tatsächlich abgerufenen Bytes prüfen. Keine Inline-Regeln entfernen, solange
Browser noch die ältere Fassung laden können oder der Sandbox-Vergleich fehlt.
