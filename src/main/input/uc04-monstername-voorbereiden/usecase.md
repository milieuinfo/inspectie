# UC04 — Monstername voorbereiden

| | |
|---|---|
| Context | kantoor |
| Primaire actor | toezichthouder (TH1) |
| Andere actoren | TOBE |
| Trigger | een inspectietype van de geplande controle heeft een analyseopdracht |

Overzicht van de keten: [`analyse/use-cases.md`](../../../../analyse/use-cases.md).

## Doel

De staalname klaarzetten: emissiepunt, analyseopdracht, monsternamenummer en monsternameverslag, zodat
op het terrein alleen nog genomen en getekend moet worden. Optioneel: een monstername kan ook ad hoc
op het terrein (UC08).

## Begintoestand

**T03 controle voorbereid**, met een inspectietype waarvoor een analyseopdracht bestaat.

## Hoofdscenario

1. De toezichthouder selecteert het **emissiepunt** (locatie) uit het stamdossier.
2. Bestaat het emissiepunt in TOBE, dan opent hij het in TOBE; anders maakt hij het **emissiepunt aan**
   in TOBE.
3. Hij laat de **analyseopdracht** genereren (TOBE).
4. Hij vult de **informatie voor de monstername** in: herkomst van het monster, wijze van monstername,
   plaats van monstername, beschrijving of schets, verwijzing naar rechtsbrononderdelen (standaard in
   het document), naam exploitant, wijze van informeren, behandeling tegenanalyse.
5. Het systeem genereert het **monsternameverslag** (zonder handtekeningen).
6. De toezichthouder registreert het **monsternamenummer**.
7. Het systeem maakt een **opvolgtaak**: "opvolging analyseverslag monsternamenummer over X dagen"
   (bewaakt door UC24).

## Alternatieve en uitzonderingsscenario's

- **1a. Geen emissiepunt** (bv. lozing zonder vergunning, blusschuim van de brandweer): het emissiepunt
  wordt in TOBE aangemaakt als nieuw punt, met de locatie van de vermoedelijke lozing.

## Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| **T04 monstername voorbereid** | UC05 terreincontrole starten, daarna UC08 monstername uitvoeren |

## Gegevens

Emissiepunt (verwijzing naar TOBE/RIEPR), analyseopdracht (verwijzing naar TOBE), monsternamenummer,
monsternameverslag (concept), opvolgtaak.

## Regelgeving

- Kaderdecreet, art. 15, §1, 2°: monsters nemen of laten nemen en metingen, proeven en analyses
  uitvoeren.
- VLAREM II, art. 4.2.5.3.1 e.v. (zelfcontrole van afvalwater), als vergelijkingsbasis voor de toetsing
  (UC11).

## VHP

Niet naar het VHP. Het monsternameverslag kan later als bijlage (stuk) bij een pv mee (UC16).

## Bron

Userflow *voorbereiding controle*: "bestaat emissiepunt in TOBE?", "maak emissiepunt aan", "genereer
analyseopdracht", "vul informatie monstername in", "genereer monsternameverslag", "registreer
monsternamenummer", "registreer taak: opvolging analyseverslag over X dagen". Notities in de flow:
emissiepunten staan nog niet consequent in TOBE; het monsternameverslag is niet gepland in TOBE.

## Open vragen

<!-- TODO: wordt het monsternameverslag in DBS of in TOBE gemaakt en ondertekend? De flow vraagt "liever in TOBE? Quid handtekening?" -->
<!-- TODO: hoeveel dagen is "X dagen" voor de opvolging van het analyseverslag, en hangt dat af van het inspectietype? -->
