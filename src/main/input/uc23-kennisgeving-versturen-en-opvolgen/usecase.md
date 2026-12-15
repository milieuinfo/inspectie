---
begin: [T17, T20]
eind: [T17, T19, T20]
---

# UC23 — Kennisgeving versturen en opvolgen

| | |
|---|---|
| Context | kantoor (versturen) + systeem (opvolgen) |
| Primaire actor | toezichthouder (TH1) |
| Andere actoren | VHP (kennisgeving-module, Magda Documentendienst, eBox, bpost), ontvangers |
| Trigger | een bestuursdocument is geregistreerd in het VHP |

Overzicht van de keten: [`analyse/use-cases.md`](../../../../analyse/use-cases.md).

## Doel

Het bestuursdocument via het VHP ter kennis geven aan de juiste ontvangers, en per ontvanger opvolgen of
de kennisgeving gelukt is, zodat termijnen kunnen beginnen te lopen.

## Begintoestand

**T17 geregistreerd in het VHP**, of **T20 kennisgeving mislukt** (opnieuw versturen).

## Hoofdscenario

1. Het systeem stelt de **ontvangers** voor uit de soort van het stuk, allemaal aangevinkt. Een
   **verplichte** ontvanger kan niet uitgevinkt worden; een **voorgestelde** wel.

   | Stuk | Verplicht | Voorgesteld |
   |---|---|---|
   | pv | parket, beboetingsinstantie (Kaderdecreet, art. 9, §2); de herstelinstantie als die niet wijzelf zijn en er mogelijk maatregelen nodig zijn (art. 9, §5; UC22) | vermoedelijke overtreder(s): een afschrift kan altijd (art. 9, §4) |
   | verslag van vaststelling | beboetingsinstantie (art. 9, §2); de herstelinstantie zoals bij een pv | vermoedelijke overtreder(s) |
   | waarschuwing | adressant(en) (art. 10) | — |
   | uitvoerbaar gewaarmerkte beslissing (UC22, stap 9) | adressant(en): de kennisgeving is de betekening (art. 70, §2); bij een beveiligingsbeslissing van een toezichthouder ook de herstelinstantie die moet bekrachtigen (art. 67, §2) | — |
   | bekrachtigingsbeslissing, andere beslissing (aanmaning, start herstelprocedure, …) | adressant(en) (art. 67, §2) | — |
   | controleverslag na een bezoek aan een GPBV-installatie | exploitant, binnen 60 dagen na het bezoek (Omgevingshandhavingsbesluit, bijlage 5, art. 7) | — |
   | ander controleverslag, schriftelijke raadgeving | — | exploitant |

   De toezichthouder kan **externe entiteiten** toevoegen uit een lijst van overheden met OVO-code (VMM,
   OVAM, gemeente, …; beslisdocument A9).
2. Het systeem past de **regel voor ontvangers** toe: een belanghebbende ontvangt het stuk alleen als hij
   betrokken is bij minstens één vastgesteld feit in dat stuk. Overheden vallen buiten die regel. Een
   stuk zonder feiten (controleverslag, raadgeving) gaat naar de exploitant van de gecontroleerde
   exploitatie (beslisdocument A10).
3. De toezichthouder controleert per ontvanger het adres en de **verzendoptie**. Het systeem stelt die
   voor uit de soort:

   | Stuk | Verzendoptie | Lager kiezen |
   |---|---|---|
   | uitvoerbaar gewaarmerkte beslissing (ook de schriftelijke bevestiging van een mondelinge beveiligingsbeslissing) | aangetekend met ontvangstbevestiging | niet onder *aangetekend*: beveiligde zending verplicht (art. 67, §1; art. 70, §2) |
   | bekrachtigingsbeslissing | aangetekend | niet: beveiligde zending verplicht (art. 67, §2) |
   | waarschuwing, andere beslissing met een termijn | aangetekend | kan, met een waarschuwing: de aanvang van de termijn is dan niet aantoonbaar |
   | afschrift van een pv of verslag van vaststelling aan de overtreder | niet aangetekend | — |
   | controleverslag (ook GPBV), schriftelijke raadgeving | niet aangetekend | — |
   | aan een overheid (parket, beboetingsinstantie, herstelinstantie, externe entiteit) | niet aangetekend | — |

   *Papieren verzending garanderen* staat uit, zoals het VHP aanraadt; de toezichthouder kan het per
   ontvanger aanzetten. Een stuk dat in de eBox past, gaat anders niet ook op papier.
4. Het systeem zorgt dat elke ontvanger als **belanghebbende in het VHP** staat. Parket,
   beboetingsinstantie en herstelinstantie hebben hun rol op het feit al (UC22); een externe entiteit
   wordt aangemaakt als overheidsdienst (OVO-code), **niet** gekoppeld aan het vastgesteld feit.
5. Het systeem verstuurt de **kennisgeving** (`POST /aansluiter/v2/kennisgevingen`, met de `stukIds` en
   per ontvanger de `belanghebbendeId`, de `verzendoptie` en `garandeerVerzendingOpPapier`).
6. Het systeem **volgt per ontvanger** de status op: in behandeling, geslaagd, gefaald; de soort
   bezorging (eBox, papier of beide), eBox gelezen, de bpost-status met haar geschiedenis (afgeleverd,
   teruggestuurd), het tijdstip van verzending en van afgifte aan bpost.
7. Bij **aangetekend met ontvangstbevestiging op papier**: het systeem stelt de datum van ontvangst voor
   uit de bpost-status *afgeleverd*; de toezichthouder kijkt die na op het ontvangstbewijs, dat hij uit
   het VHP downloadt, en het systeem vult ze in het VHP in (`datumOntvangstbevestiging`).
8. Het systeem bepaalt per ontvanger de **datum van kennisgeving** en berekent de **einddatum** van de
   termijnen (UC24).

## Alternatieve en uitzonderingsscenario's

- **1a. Alle ontvangers uitgevinkt** (alleen mogelijk bij een stuk zonder verplichte ontvanger): er gaat
  geen kennisgeving uit. Het systeem bewaart wie dat besliste en wanneer; het stuk blijft geregistreerd in
  het VHP (T17) en de keten stopt voor dit stuk.
- **6a. Gefaald** (adres onvolledig of onbekend, fout bij de documentendienst, te veel of te grote
  stukken): het systeem maakt een taak; de toezichthouder past adres of verzendoptie aan en verstuurt
  opnieuw. Er loopt geen termijn voor die ontvanger.
- **6b. Niet afgehaald of teruggestuurd** (bpost-status *teruggestuurd*): het systeem maakt een taak. Bij
  een aangetekende zending loopt de termijn toch, vanaf de derde werkdag na de afgifte (art. 7; UC24).

## Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| **T19 kennisgeving geslaagd** (per ontvanger; termijn loopt) | UC24 termijnen bewaken |
| **T20 kennisgeving mislukt** (per ontvanger, met taak) | UC23 opnieuw versturen |
| **T17 geregistreerd in het VHP** (1a: geen ontvangers) | geen: de keten stopt voor dit stuk |

## Gegevens

Kennisgeving (VHP-id), ontvangers (belanghebbende, verplicht of voorgesteld, uitgevinkt door wie),
verzendoptie, papieren verzending gegarandeerd, adres, status per ontvanger, bpost-status, ontvangstbewijs,
datum van ontvangstbevestiging, tijdstippen, datum van kennisgeving.

## Regelgeving

- Kaderdecreet, art. 7: termijnen lopen vanaf de dag na het feit dat ze doet beginnen; kennisgevingen die
  een vervaltermijn doen lopen, gebeuren met een beveiligde zending; een aangetekende brief wordt geacht
  ontvangen te zijn op de derde werkdag na afgifte.
- Art. 9, §2: pv aan het openbaar ministerie, afschrift aan de beboetingsinstantie; verslag van
  vaststelling aan de beboetingsinstantie. §4: een afschrift aan wie het ten laste is opgesteld, kan
  altijd. §5: een afschrift aan de overheid die over maatregelen oordeelt, als die mogelijk nodig zijn.
- Art. 10, §2: afschrift van een waarschuwing aan de overheden die de Vlaamse Regering aanwijst.
- Art. 67, §1 en §2: de bevestiging van een mondelinge beveiligingsbeslissing en het afschrift van de
  bekrachtiging gaan met een beveiligde zending.
- Art. 70, §2: betekening van de uitvoerbaar gewaarmerkte titel bij gerechtsdeurwaardersexploot of met
  een beveiligde zending.
- Omgevingshandhavingsbesluit, bijlage 5, art. 7: het verslag na een bezoek aan een GPBV-installatie
  binnen 60 dagen aan de exploitant.

## VHP

`PostKennisgevingDto` (`stukIds`, `kennisgevingBelanghebbenden` met `belanghebbendeId`, `verzendoptie`
(`NIET_AANGETEKEND`, `AANGETEKEND`, `AANGETEKEND_MET_ONTVANGSTBEVESTIGING`), `garandeerVerzendingOpPapier`,
adressen); opvolgen met `GetKennisgevingDto` (`bezorgingSoort`, `eboxStatus`, `paperStatus` met
`tijdstipAfgeleverd` en de bpost-status, `tijdstipKennisgevingVerstuurd`) en de notificatie
*KENNISGEVING_GEFAALD* (UC27); de datum van ontvangstbevestiging met `PUT
/aansluiter/v1/kennisgevingen/{id}` (alleen bij aangetekend met ontvangstbevestiging op papier);
ontvangstbewijs via de kennisgeving-module. Volgens het VHP is een kennisgeving via het VHP een
beveiligde zending (eBox of aangetekend), krijgen parketten voorlopig alles op papier, en legt het VHP
geen ontvangers of verzendwijze op: dat bepaalt de regelgeving (FAQ *kennisgeving*, 14/12/2026).

## Bron

Userflow *pv opmaken*: "selecteer ontvangers (belanghebbenden (hoedanigheid), entiteiten VMM, OVAM
(OVO-code), gerecht)", "Maak melding PV externe entiteiten". De flow zei dat het VHP niet naar externe
entiteiten verstuurt; op 9/12/2026 is afgesproken dat ook externe entiteiten een kennisgeving via het VHP
krijgen. Opvolging per ontvanger: `vhp-afstemming.md` §1 (stuk). Verplichte en voorgestelde ontvangers,
verzendoptie en ontvangstbevestiging: toets van 14/12/2026.

## Open vragen

In het [beslisdocument](../../../../analyse/beslisdocument.md): A9, A10, C11.
