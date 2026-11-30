# LOFT SNL · Contentful-Demovorlage

Nur für eine ausdrücklich beauftragte LOFT-SNL-Demo-Landingpage, auch wenn sie
zusammen mit der zugehörigen Mail beauftragt wird. Nutze das aktuelle
Projektbriefing. Kein Blueprint- oder CF-Testbauplan, keine Regio-LP und
kein Import des Referenz-HTML. E-Mail, Website-Runtime und WordPress unverändert
lassen.

| Reihenfolge | Kanonischer Baustein | Inhalt |
| --- | --- | --- |
| 1 | `hero-split` | Projekt, Ort und primärer CTA; passendes freigegebenes Projektfoto für 16:9 |
| 2 | `benefits-3col` | Projektdaten, Lage und Ausstattung; feste Icons erhalten |
| 3 | `teaser-split-image-right` | Erster thematisch eigenständiger Projektteaser |
| 4 | `teaser-split-image-left` | Zweiter Projektteaser |
| 5 | `teaser-split-image-right` | Dritter Projektteaser |
| 6 (optional) | `counter-animated` | Nur bei drei belegten, für das kanonische Modul geeigneten Kennzahlen; sonst ganz weglassen |
| 7 | [Separater Demo-Kontaktblock](loft-snl-contact-demo.html) | Unverändert und außerhalb der allgemeinen Modulbibliothek |

Lade für Positionen 1–6 die jeweils vollständigen benötigten Modulblöcke aus
der Component Library. Wende Building Policy, Modulsperren, dokumentierte
Spacer und die normale Wurzel an. Kein Sticky-CTA, kein zusätzliches
JavaScript, kein eigenes Seiten-CSS. Alle Projekt-CTAs in Hero und Teasern
springen auf `#loft-contact-form`.

Nutze reale Projektfotos, prüfe Eignung für die vorgesehenen Ausschnitte
(16:9 im Hero, 4:3 in den Teasern). Wenn kein geeignetes Hero-Standbild
vorliegt, nimm ein passendes, freigegebenes Projektfoto aus der Galerie.
Falls ein Bildslot nicht mit einem gelieferten Projektfoto belegbar ist,
benenne die Lücke und verwende nur einen dokumentierten Demo-Platzhalter.
Erfinde keine Objektbilder, Verkaufsargumente, Adressen, Bestandszahlen,
Preise oder Verfügbarkeiten. Projektwerte aus einem historischen Mailing
sind keine bestätigte aktuelle Verfügbarkeit.

Der Kontaktbereich zeigt Vorname, Nachname, E-Mail, Telefonnummer und drei
Rückrufzeiten wie die Referenz, ist aber vollständig deaktiviert. Keine
echte Formularhülle, Submit-Route, Eingabe oder Datenerfassung. Keine
Formularanlage und keine Veröffentlichung. Verwende den HTML-Block exakt.

Prüfe das vollständige HTML mit
`python3 <skill-verzeichnis>/scripts/validate_modules.py <seite.html> --new-page loft-snl`.
Nur bei erfolgreicher Prüfung des vollständigen HTML und freiem Slug den
Entwurf über die konfigurierte Contentful-Integration anlegen und zurücklesen.
Nur einen belegten Vorschaulink ausgeben. Eine zugehörige Mail darf nur einen
verifizierten, für den Test nutzbaren Vorschau-Link als CTA-Ziel übernehmen.
