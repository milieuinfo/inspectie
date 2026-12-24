---
begin: [T02]
eind: [T03]
---

# UC03 — Controle inhoudelijk voorbereiden

| | |
|---|---|
| Context | kantoor |
| Primaire actor | toezichthouder (TH1) |
| Andere actoren | TOBE (meetapparatuur, emissiepunten) |
| Trigger | een geplande controle |

Overzicht van de keten: [`analyse/use-cases.md`](../../../../analyse/use-cases.md).

## Doel

De informatie verzamelen die de toezichthouder op het terrein nodig heeft, zodat de controle snel en
volledig kan verlopen. Deze use case is optioneel: een controle kan ook zonder voorbereiding starten.

## Begintoestand

**T02 controle gepland**.

## Hoofdscenario

1. De toezichthouder opent de geplande controle en start de voorbereiding.
2. Hij **selecteert informatie uit het stamdossier**: contactpersonen, activiteiten, vergunningen,
   vergunde rubrieken, bijzondere voorwaarden, RIE-installaties, terreinobjecten.
3. Hij **selecteert informatie uit eerdere controles**: openstaande actiepunten en aanmaningen,
   eerdere vaststellingen, eerdere pv's, eerdere monsternames, openstaande meldingen en klachten.
4. Hij selecteert andere informatie: relevante wetgeving, notities.
5. Per inspectietype:
   1. bestaat er een **inhoudelijke voorbereiding** (wizard), dan vult hij die in en selecteert hij
      de themagegevens;
   2. bestaat er een **analyseopdracht** voor het inspectietype, dan gaat hij naar UC04;
   3. hij haalt de taken voor dit inspectietype op.
6. Hij reserveert de **meetapparatuur**.
7. Het systeem maakt een **printout** (en laadt de informatie in voor mobiel gebruik).

## Alternatieve en uitzonderingsscenario's

- **Controles van vóór DBS**: er wordt bij de start niets gemigreerd; een eventuele migratie komt
  helemaal op het einde van het project (beslisdocument, A18). DBS toont controles
  uit DBS en de dossiers uit het VHP (UC96); oudere controles staan in de huidige systemen, tot die
  uitgefaseerd worden.
- **5a. Geen inspectieformulier of voorbereiding voor het inspectietype**: overslaan.
- **5b. Informatie opvragen bij externen** nodig vóór het bezoek: dit gebeurt bij dezelfde controle
  (UC06), niet als aparte controle.

## Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| **T03 controle voorbereid** | UC04 monstername voorbereiden, UC06 informatie opvragen, UC05 controle starten |

## Gegevens

Selectie van informatie bij de controle (verwijzingen naar stamdossier, vergunningen, eerdere
vaststellingen en actiepunten), voorbereidingsgegevens per inspectietype, reservering van
meetapparatuur, printout.

## Regelgeving

Geen specifieke bepaling; de voorbereiding ondersteunt de toezichtrechten van art. 11–19 van het
Kaderdecreet.

## VHP

Niet naar het VHP. Wel **lezen**: eerdere handhavingsdossiers en vastgestelde feiten op de
belanghebbende of locatie (recidive-module, VHP-domein: enkel opzoeken).

## Bron

Userflow *voorbereiding controle*: "selecteer informatie", "voor inspectietype bestaat inhoudelijke
voorbereiding?", "wizard voorbereiding openen", "reserveer meetapparatuur", "genereer printout".

## Open vragen

In het [beslisdocument](../../../../analyse/beslisdocument.md): B3.
