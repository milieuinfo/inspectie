---
begin: [T05, T06, T08, T09, T11]
eind: [T05, T12, T13]
---

# UC12 — Controle afsluiten (en heropenen)

| | |
|---|---|
| Context | beide |
| Primaire actor | toezichthouder (TH1) |
| Andere actoren | — |
| Trigger | de toezichthouder vindt de controle volledig |

Overzicht van de keten: [`analyse/use-cases.md`](../../../../analyse/use-cases.md).

## Doel

De controle afsluiten, zodat ze de basis kan zijn voor een bestuursdocument, en bepalen of er een
schending is.

## Begintoestand

Een open controle: T05, T06, T08, T09 of T11. Er loopt geen analyse meer (niet T10).

## Hoofdscenario

1. De toezichthouder kiest *sluit controle af*.
2. Het systeem controleert de **volledigheid**:
   - elke vaststelling heeft een oordeel (het oordeel is niet meer leeg);
   - elke vaststelling met normschending, inbreuk of misdrijf hangt aan een vastgesteld feit met een
     rechtsbrononderdeel en minstens één belanghebbende;
   - er loopt geen analyse meer.

   Het systeem **waarschuwt** (zonder te blokkeren) als een emissiepunt nog niet uit RIEPR of TOBE
   gekoppeld is (UC07, 4c; beslisdocument, A19).
3. Het systeem registreert de **eindtijd** (overgeslagen als ze al ingevuld was).
4. Het systeem sluit de controle en bepaalt de eindtoestand: **met schending** als minstens één
   vaststelling een normschending, inbreuk of misdrijf is; anders **zonder schending** (alleen
   *controle geen schending*, of ook een dreigende schending: die komt in het controleverslag, zo nodig
   met een raadgeving).
5. Het systeem vraagt of er een **controleverslag** moet komen (optioneel, UC13; beslisdocument, A7).
   Was het een bezoek aan een GPBV-installatie, dan is het verslag verplicht: het systeem maakt een taak
   met de termijnen van 60 dagen (aan de exploitant) en 4 maanden (openbaar), die UC24 bewaakt
   (Omgevingshandhavingsbesluit, bijlage 5, art. 7).

## Alternatieve en uitzonderingsscenario's

- **2a. Onvolledig**: het systeem toont wat ontbreekt; de toezichthouder vult aan (UC09) of gaat terug
  naar een inspectietype (UC07).
- **Heropenen**: een afgesloten controle kan heropend worden **zolang er nog geen ondertekend
  bestuursdocument** op steunt (controleverslag, raadgeving, waarschuwing, pv, verslag van
  vaststelling). De controle keert terug naar **T05 controle gestart**. Na een ondertekening ligt de
  inhoud vast (art. 4: geen wijzigingen in het digitaal klassement); nieuwe feiten gaan dan in een
  nieuwe controle.

## Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| **T12 controle afgesloten zonder schending** | UC13 controleverslag (optioneel), UC14 schriftelijke raadgeving, of einde (de controle blijft in het stamdossier) |
| **T13 controle afgesloten met schending** | UC13, UC14, UC15 waarschuwing, UC16 pv of verslag van vaststelling, UC17 publieke schade vaststellen |
| **T05 controle gestart** (heropend) | UC07, UC09 |

## Gegevens

Status en eindtijd van de controle, uitkomst (met of zonder schending).

## Regelgeving

Kaderdecreet, art. 9, §2: vaststellingen zonder misdrijf, inbreuk of normschending *kunnen* in een
controleverslag; met schending in een pv (misdrijf) of verslag van vaststelling (inbreuk,
normschending). Art. 10: raadgeving of waarschuwing in plaats van een pv.

## VHP

Niet naar het VHP. Een controle zonder schending krijgt geen handhavingsdossier.

## Bron

Userflow *controle registreren*: "controle volledig? → sluit controle af → genereer controleverslag? →
Registreer eindtijd (optioneel)". Heropenen: afspraak 9/12/2026.

## Open vragen

Geen.
