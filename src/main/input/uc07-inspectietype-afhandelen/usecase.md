---
begin: [T05, T06, T07]
eind: [T06]
---

# UC07 — Inspectietype afhandelen

| | |
|---|---|
| Context | beide |
| Primaire actor | toezichthouder (TH1 of TH2) |
| Andere actoren | — |
| Trigger | de controle is gestart; de toezichthouder kiest een inspectietype |

Overzicht van de keten: [`analyse/use-cases.md`](../../../../analyse/use-cases.md).

## Doel

Per inspectietype (thema) de waarnemingen vastleggen die de controle oplevert: het inspectieformulier,
de themaspecifieke gegevens en de metingen. Dit is de lus van de controle: de use case herhaalt zich
tot alle inspectietypes behandeld zijn.

Themaspecifieke gegevens en metingen zijn **waarnemingen over een object** (beslisdocument, A19). De
naam of identificatie hoort bij het object (*buis X*, *stal A*); elke waarde die de toezichthouder
vaststelt (diameter 100 mm, materiaal PVC, 80 zoogkoeien) is een waarneming op het moment van de
controle. Het object is blijvend: het hoort bij het stamdossier en wordt bij een volgende controle
teruggevonden. Het oordeel over de waarnemingen is een vaststelling (UC09).

## Begintoestand

**T05 controle gestart** (of **T06** van een vorig inspectietype, of **T07 monster genomen**).

## Hoofdscenario

1. De toezichthouder kiest een inspectietype dat nog niet behandeld is.
2. Bestaat er een analyseopdracht voor het inspectietype en moet er een monster genomen worden, dan
   gaat hij eerst naar UC08.
3. Bestaat er een **inspectieformulier** voor het inspectietype, dan opent hij het; de gegevens uit de
   voorbereiding zijn voorgevuld.
4. Afhankelijk van de samenstelling van het formulier:
   1. het **object** kiezen of aanmaken waarover de gegevens gaan (bv. stal A). Het formulier bepaalt
      de objectsoort en de bron (UC82): een object uit het stamdossier (voorgevuld uit de voorbereiding),
      een nieuw object in eigen beheer, of een **emissiepunt uit RIEPR of TOBE**, dat alleen gekozen
      kan worden;
   2. **themaspecifieke gegevens** registreren: per gegeven een waarde over het object (bv.
      zoogkoeien: 80);
   3. de **belanghebbende en hoedanigheid** koppelen (standaard uit het stamdossier of de controle);
   4. een **locatie** koppelen (standaard die van het object, anders die van de controle; optioneel op
      een kaart);
   5. **metingen** registreren: grootheid, waarde, eenheid, meetapparatuur (standaard die van de
      toezichthouder of de vorige invoer), toezichthouder (standaard die van de controle);
   6. **afgeleide waarden berekenen en registreren** (volgens het kwaliteitshandboek);
   7. **foto's, geluidsopnames of video** maken;
   8. een **taak** registreren (UC92).
5. Het systeem markeert het inspectietype als behandeld.
6. Zijn er nog inspectietypes, dan opnieuw vanaf stap 1.

## Alternatieve en uitzonderingsscenario's

- **3a. Geen inspectieformulier**: het inspectietype wordt behandeld zonder themagegevens; de
  toezichthouder registreert alleen vaststellingen (UC09). Toegelaten (afspraak 9/12/2026).
- **4a. Vaststelling vanuit een gegeven**: de toezichthouder selecteert een of meer gegevens en kiest
  *vaststelling* (UC09). De vaststelling opent met de waarnemingen gekoppeld en object, locatie,
  belanghebbende, inspectietype, stukken en het voorgestelde rechtsbrononderdeel voorgevuld; hij kiest
  het oordeel en komt daarna terug in deze lus (beslisdocument, A19).
- **4b. Notitie over het stamdossier** (bv. nieuwe contactpersoon, nieuwe vergunning aangevraagd): UC91,
  op elk moment, zonder werk te verliezen.
- **4c. Emissiepunt ontbreekt in RIEPR of TOBE**: de toezichthouder maakt het aan in TOBE (de
  applicatie toont een link). Intussen registreert hij de gegevens en vaststellingen zonder
  emissiepunt, met locatie, foto en omschrijving. Het systeem maakt een **taak** (UC92) *emissiepunt
  aanmaken en koppelen*, die sluit zodra het punt gekoppeld is.
- **4d. Signaal bij een norm** (*nice to have*): waar een norm gestructureerd beschikbaar is, toont het
  systeem naast het gegeven dat het de norm overschrijdt, met één klik naar 4a. Het systeem maakt nooit
  zelf een vaststelling.

## Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| **T06 inspectietype afgehandeld**, er blijven types over | UC07 (volgend type) |
| **T06 inspectietype afgehandeld**, alle types behandeld | UC09 vaststelling registreren, UC10 terreinwerk beëindigen (terrein), UC12 controle afsluiten (kantoor) |

## Gegevens

Ingevuld inspectieformulier, object (soort, identificatie, bron: stamdossier, eigen beheer, RIEPR of
TOBE), themaspecifieke gegevens, metingen (grootheid, waarde, eenheid, meetapparatuur, tijdstip),
afgeleide waarden, media (stukken), locatie, belanghebbende. Themaspecifieke gegevens en metingen zijn
allebei waarnemingen in de zin van SSN/SOSA, met het object als feature of interest en een andere
procedure (tellen of kijken, of een meettoestel) (later datavoorbeeld).

## Regelgeving

- Kaderdecreet, art. 15 (metingen, proeven, analyses) en art. 16 (vaststellingen met audiovisuele
  middelen: het middel, de start en het einde van een opname worden vermeld in het pv of verslag van
  vaststelling waarbij de opname gevoegd wordt).

## VHP

Niet rechtstreeks. Media kunnen later als stuk (bijlage, of `audioVideoUpload`) met een pv mee (UC16,
UC22).

## Bron

Userflow *controle registreren*: de lus "Inspectie-formulier voor dit inspectietype? → Open
inspectieformulier → … → Alle inspectie-types behandeld?".

## Open vragen

In het [beslisdocument](../../../../analyse/beslisdocument.md): B7. Beslist: A19.
