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

## Begintoestand

**T05 controle gestart** (of **T06** van een vorig inspectietype, of **T07 monster genomen**).

## Hoofdscenario

1. De toezichthouder kiest een inspectietype dat nog niet behandeld is.
2. Bestaat er een analyseopdracht voor het inspectietype en moet er een monster genomen worden, dan
   gaat hij eerst naar UC08.
3. Bestaat er een **inspectieformulier** voor het inspectietype, dan opent hij het; de gegevens uit de
   voorbereiding zijn voorgevuld.
4. Afhankelijk van de samenstelling van het formulier:
   1. **themaspecifieke gegevens** registreren;
   2. de **belanghebbende en hoedanigheid** koppelen (standaard uit het stamdossier of de controle);
   3. een **locatie** koppelen (standaard de locatie van de controle; optioneel op een kaart);
   4. **metingen** registreren: grootheid, waarde, eenheid, meetapparatuur (standaard die van de
      toezichthouder of de vorige invoer), toezichthouder (standaard die van de controle);
   5. **afgeleide waarden berekenen en registreren** (volgens het kwaliteitshandboek);
   6. **foto's, geluidsopnames of video** maken;
   7. een **taak** registreren (UC92).
5. Het systeem markeert het inspectietype als behandeld.
6. Zijn er nog inspectietypes, dan opnieuw vanaf stap 1.

## Alternatieve en uitzonderingsscenario's

- **3a. Geen inspectieformulier**: het inspectietype wordt behandeld zonder themagegevens; de
  toezichthouder registreert alleen vaststellingen (UC09). Toegelaten (afspraak 9/12/2026).
- **4a. Er blijkt een schending**: de toezichthouder registreert meteen een vaststelling (UC09) en komt
  daarna terug in deze lus.
- **4b. Notitie over het stamdossier** (bv. nieuwe contactpersoon, nieuwe vergunning aangevraagd): UC91,
  op elk moment, zonder werk te verliezen.

## Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| **T06 inspectietype afgehandeld**, er blijven types over | UC07 (volgend type) |
| **T06 inspectietype afgehandeld**, alle types behandeld | UC09 vaststelling registreren, UC10 terreinwerk beëindigen (terrein), UC12 controle afsluiten (kantoor) |

## Gegevens

Ingevuld inspectieformulier, themaspecifieke gegevens, metingen (grootheid, waarde, eenheid,
meetapparatuur, tijdstip), afgeleide waarden, media (stukken), locatie, belanghebbende. De metingen zijn
waarnemingen in de zin van SSN/SOSA (later datavoorbeeld).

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

<!-- TODO: wie beheert de inspectieformulieren en de OHP-codes (flow: "nadenken over beheer van OHP-codes")? -->
