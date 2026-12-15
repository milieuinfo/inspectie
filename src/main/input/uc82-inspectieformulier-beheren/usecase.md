# UC82 — Inspectieformulier per inspectietype beheren

| | |
|---|---|
| Context | kantoor |
| Primaire actor | wie het functioneel beheer doet (beslisdocument, B7) |
| Andere actoren | — |
| Trigger | een nieuwe of gewijzigde inhoud moet in gebruik komen |

Overzicht van de keten: [`analyse/use-cases.md`](../../../../analyse/use-cases.md).

**Voorstel van de analyse (11/12/2026)**, af te stemmen met de business (beslisdocument, A16). Beheer,
buiten de keten: verandert geen toestand.

## Doel

Per inspectietype het inspectieformulier vastleggen dat de toezichthouder in UC07 invult: de vragen, de themaspecifieke gegevens en de metingen. Een nieuw inspectietype in DBS begint met zijn formulier.

## Begintoestand

Geen.

## Hoofdscenario

1. De beheerder maakt een nieuwe versie aan of wijzigt een ontwerp. Per formulier legt hij vast
   (beslisdocument, A19):
   - de **objectsoort** waarover de gegevens gaan (bv. stal, buis, emissiepunt) en de **bron**: eigen
     beheer in het stamdossier (standaard), of een bronsysteem (RIEPR, TOBE) waaruit het object alleen
     gekozen kan worden; emissiepunten komen altijd uit RIEPR of TOBE;
   - per gegeven een voorgesteld **rechtsbrononderdeel**, dat in UC09 voorgevuld wordt en dat de
     toezichthouder kan aanpassen of aanvullen;
   - per gegeven, waar ze gestructureerd beschikbaar is, een **norm** voor het signaal in UC07
     (*nice to have*).
2. Hij test de versie zonder dat gebruikers ze zien.
3. Hij activeert de versie, met een ingangsdatum; de vorige versie blijft bewaard voor wat er al mee
   gemaakt werd.

## Eindtoestanden

Ongewijzigd.

## Gegevens

Inspectieformulier (inspectietype, versie, ingangsdatum), objectsoort en bron, de vragen en gegevens erin, per gegeven een voorgesteld rechtsbrononderdeel en eventueel een norm, de codes van het Omgevingshandhavingsplan (OHP).

## Regelgeving

Geen.

## VHP

Geen.

## Bron

Storymap (Gliffy): *Observatieset per thema beheren* en de thema-uitrol (*Observatieset Milieu algemeen*, *Seveso*, …). De Gliffy spreekt van *observatieset*; de use cases (UC07) en de userflows van *inspectieformulier*, dat we volgen ([`analyse/bronnen/storymap/`](../../../../analyse/bronnen/storymap/)).

## Open vragen

Beslisdocument B7 (wie beheert), A16. Beslist: A19.
