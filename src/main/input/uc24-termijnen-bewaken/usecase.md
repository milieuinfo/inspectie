---
begin: [T10, T19, T22, T24]
eind: [T21, T25]
---

# UC24 — Termijnen bewaken

| | |
|---|---|
| Context | systeem |
| Primaire actor | DBS (de applicatie) |
| Andere actoren | toezichthouder (ontvangt de opvolgtaak) |
| Trigger | dagelijks; of een gebeurtenis die een termijn doet beginnen of eindigen |

Overzicht van de keten: [`analyse/use-cases.md`](../../../../analyse/use-cases.md).

## Doel

De schakel tussen "de termijn loopt" en de volgende stap: bij het verstrijken van een termijn, of bij een
melding van uitvoering, een **opvolgtaak** maken zodat de opvolging niet vergeten wordt.

## Begintoestand

- **T19 kennisgeving geslaagd**: een actiepunt met een uitvoeringstermijn als duur;
- **T10 wacht op analyseresultaten**: opvolgtaak "analyseverslag over X dagen" (UC04);
- **T22 uitvoering gemeld** (UC25);
- een verplicht verslag na een bezoek aan een GPBV-installatie: binnen 60 dagen aan de exploitant,
  binnen 4 maanden openbaar (UC12, UC13; Omgevingshandhavingsbesluit, bijlage 5, art. 7);
- **T24 vervolgstap geregistreerd**: een termijn verlengd in een schriftelijke overeenkomst (UC26);
- een gevraagde informatie met termijn (UC06), een herstelprocedure (beslissing binnen 180 dagen, art. 54);
- een beveiligingsbeslissing van een toezichthouder die een herstelinstantie moet bekrachtigen (binnen
  veertien dagen, art. 67, §2), een ontvangen of eigen overdracht (UC29), een bekrachtigingsbeslissing
  (afschrift aan de adressanten binnen twee werkdagen).

## Hoofdscenario

1. Na een geslaagde kennisgeving berekent het systeem per ontvanger en per actiepunt de **einddatum**:
   termijn als duur + aanvang volgens art. 7: de termijn loopt vanaf de dag na de kennisgeving, in
   kalenderdagen; een aangetekende zending geldt als ontvangen op de derde werkdag na de afgifte bij de
   post, dus de termijn loopt vanaf de dag daarna. Het systeem vult de `einddatum` in het VHP aan waar die bestaat (UC18,
   UC19).
2. Het systeem bewaakt dagelijks alle lopende termijnen.
3. Een termijn nadert: het systeem toont hem in de werkvoorraad (UC94).
4. Een termijn verstrijkt **zonder** melding van uitvoering: het systeem maakt een **opvolgtaak** voor de
   toezichthouder, met een voorstel voor de volgende stap:

   | Herkomst van het actiepunt | Voorstel |
   |---|---|
   | waarschuwing | opvolgcontrole (UC02); is de termijn genegeerd, een aanvankelijk pv of verslag van vaststelling in hetzelfde dossier (UC16); tijdig in regel: spoor sanctie gesloten |
   | aanmaning, herstelschikking | opvolgcontrole (UC02); daarna herstelprocedure (UC18) |
   | beveiligings- of herstelbeslissing | opvolgcontrole (UC02); uitvoerbaar waarmerken en bezorgen aan de gerechtsdeurwaarder, ook voor de inning van een verbeurde dwangsom (UC26); ambtshalve uitvoering (art. 71) |
   | raadgeving, controleverslag, intern | opvolgcontrole (UC02) |

5. Bij een **melding van uitvoering** (T22): een opvolgtaak om de uitvoering te controleren (UC02, of een
   administratieve controle UC06).
6. Het systeem bewaakt per vastgesteld feit het verval van de mogelijkheid tot een bestuurlijke sanctie
   (Kaderdecreet, art. 35) en de verjaring van het herstel (art. 50). Verstrijkt een van beide, dan is
   het betrokken spoor gesloten; zijn beide sporen gesloten, dan is het feit afgehandeld (T25;
   beslisdocument, A3 en A11).

## Alternatieve en uitzonderingsscenario's

- **Ingelezen dossier** (UC31): geen opvolgtaken voor termijnen die buiten DBS gestart werden;
  alleen voor een stap die in DBS gezet werd (afspraak 11/12/2026).
- **Termijn verlengd** in een schriftelijke overeenkomst: de einddatum schuift mee; vervolgstap
  *overeenkomst verlenging termijn* (UC26).
- **Kennisgeving aan een van de ontvangers mislukt**: voor die ontvanger loopt er geen termijn.

## Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| **T21 termijn verstreken** (met opvolgtaak) | UC02 controle plannen, UC16 pv opmaken, UC18 beslissing over publieke schade |
| opvolgtaak na **T22** | UC02 / UC06 |
| **T25 feit afgehandeld** (verval of verjaring) | UC28 handhavingsdossier afsluiten |

## Gegevens

Termijnen (aanvang, duur, einddatum per ontvanger), opvolgtaken.

## Regelgeving

Kaderdecreet, art. 7 (berekening van termijnen), art. 10, §2 (waarschuwing), art. 49 (aanmaning),
art. 54 (beslissing binnen 180 dagen), art. 67, §2 (bekrachtiging binnen veertien dagen), art. 70, §3
(termijnen van een uitvoerbaar gewaarmerkte beslissing lopen vanaf de dag na de betekening), art. 72
(melding van uitvoering).

## VHP

`einddatum` van een beslissing (optioneel) waar die pas na de kennisgeving bekend is.

## Bron

Afspraak 9/12/2026 (opvolging van dossiers en taken). Userflow *voorbereiding*: "opvolging
analyseverslag monsternamenummer over X dagen".

## Open vragen

In het [beslisdocument](../../../../analyse/beslisdocument.md): A3, A11, A14, B12, B15 (de
*herinnering* als mogelijke volgende stap).
