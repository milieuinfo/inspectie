---
begin: [T23, T24]
eind: [T17, T24]
---

# UC30 — Externe beslissing of extern stuk registreren

| | |
|---|---|
| Context | kantoor |
| Primaire actor | toezichthouder als herstelinstantie (TH1) |
| Andere actoren | VHP; de opsteller van het stuk (parket, rechter, beroepsinstantie, notaris, derde) |
| Trigger | de herstelinstantie ontvangt een stuk over een van haar maatregelen- of hersteldossiers dat een ander opstelde |

Overzicht van de keten: [`analyse/use-cases.md`](../../../../analyse/use-cases.md).

## Doel

Beslissingen en stukken van anderen in het maatregelenregister krijgen, zodat het register volledig is
voor notarissen, vastgoedmakelaars en de betrokkenen, en zodat de applicatie de opvolging (termijnen,
actiepunten, afsluiten) erop kan baseren. Inspectiediensten en herstelinstanties die zo'n stuk
ontvangen, moeten nakijken of het al in het VHP staat, en het anders zelf ingeven (VHP-training,
dia 23).

## Begintoestand

Een maatregelendossier (**T23** of later) of een hersteldossier, en een ontvangen stuk; na een
beroep (**T24**, beroep aangetekend) de beroepsbeslissing:

| Soort | Van | Komt in het VHP als |
|---|---|---|
| strafrechtelijke dagvaarding | parket | beslissing *dagvaarding*, extern stuk |
| gerechtelijke herstelbeslissing | rechter | beslissing *gerechtelijke herstelbeslissing*, extern stuk |
| gerechtelijke beveiligingsbeslissing | rechter (uitzonderlijk) | beslissing *gerechtelijke beveiligingsbeslissing*, extern stuk |
| beroep tegen een herstelbeslissing, herstelschikking of beveiligingsbeslissing, ook van een derde | wie in beroep gaat | vervolgstap *administratief* of *gerechtelijk beroep aangetekend* (UC26) |
| beroepsbeslissing (administratief of gerechtelijk) | minister of beroepsinstantie, Handhavingscollege, Raad van State, hof | beslissing *beroepsbeslissing* (maatregelendossier) of hersteldossierbeslissing met die instantie (hersteldossier) |
| akte van art. 85, §4 | notaris | beslissing *akte 85 §4*, stuk *afzonderlijke notariële akte* |

## Hoofdscenario

1. De toezichthouder zoekt het maatregelen- of hersteldossier waarop het stuk slaat.
2. Het systeem kijkt na of het stuk of de beslissing al in het VHP staat (stukken en beslissingen van
   het dossier). Staat het er, dan bewaart het systeem de VHP-id en stopt de use case.
3. De toezichthouder kiest de **soort** (tabel hierboven) en laadt het stuk op als **extern stuk**, met
   het stuktype dat bij de soort hoort en de referentie van de opsteller (bv. het rolnummer).
4. Hij vult de gegevens van de beslissing in: datum, adressanten, of er maatregelen aanwezig zijn
   (vanaf oktober 2026), en bij een beroepsbeslissing de instantie en *bevestiging* of *aanpassing*,
   met bij aanpassing het nieuwe type (herstelbevel, bestuursdwang, geen maatregelen).
5. Hij formuleert de opgelegde maatregelen als **actiepunten** met termijn, zodat UC24 ze bewaakt.
6. Het systeem registreert de beslissing of vervolgstap in het VHP.

## Alternatieve en uitzonderingsscenario's

- **Beroep vóór beroepsbeslissing**: een beroepsbeslissing kan pas na de vervolgstap *beroep
  aangetekend* op de beslissing waartegen het beroep loopt. Ontbreekt die, dan registreert het systeem
  eerst de vervolgstap (UC26). Bij het DABM eerst een administratief beroep, daarna een gerechtelijk
  beroep op de administratieve beroepsbeslissing.
- **Dagvaarding die het parket overschreef** (VCRO, onroerend erfgoed, Vlaamse Codex Wonen): het parket
  schrijft de dagvaarding over bij het kantoor Rechtszekerheid; ze hoeft dan nu niet in het VHP. Voor
  de decreten die in het Kaderdecreet instappen, registreert de herstelinstantie ze wel.
- **Akte van art. 85, §4**: de notaris stelt ze op bij de verkoop van een goed waarop nog niet
  uitgevoerde definitieve herstelmaatregelen rusten, als er geen attest van doorhaling is. Ze geeft de
  herstelinstantie het recht de maatregelen uit te voeren op kosten van de nieuwe eigenaar. Na een
  attest van uitvoering of doorhaling komt er geen akte meer.
- **Stuk zonder dossier bij ons**: de toezichthouder vraagt toegang aan in het VHP of meldt het aan de
  bevoegde herstelinstantie (beslisdocument, A2 en C5).

## Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| **T17 geregistreerd in het VHP** (beslissing met actiepunten) | UC23 (kennisgeving, waar nodig), UC24, UC26 |
| **T24 vervolgstap geregistreerd** (beroep aangetekend) | UC30 (beroepsbeslissing, later) |

## Gegevens

Extern stuk (soort, stuktype, opsteller, referentie, datum), beslissing (soort, datum, instantie,
bevestiging of aanpassing, maatregelen aanwezig, adressanten), actiepunten.

## Regelgeving

Kaderdecreet, art. 56 (publieke herstelvordering), art. 68 en 102/2 (beroep tegen een
beveiligingsbeslissing), art. 69 (gerechtelijke beveiligingsprocedure), art. 85 (onroerende goederen:
overschrijving, attest van doorhaling, akte), art. 98 (beroep tegen een bestuurlijke herstelbeslissing).

## VHP

`PostPubliekeSchadeBeslissingDtoV2` met `dagvaarding`, `gerechtelijkeHerstelbeslissing`,
`gerechtelijkeBeveiligingsbeslissing`, `beroepsbeslissing` of `akte85Paragraaf4`; `PostHersteldossierBeslissingDto`
met `beslissingsinstantie` (`HersteldossierBeslissingsinstantieEnum`) en `bevestigingOfAanpassing`;
`PostVervolgstapDto` voor het aangetekende beroep. Stuktypes o.a. `STRAFRECHTELIJKE_DAGVAARDING`,
`GERECHTELIJKE_HERSTELBESLISSING`, `GERECHTELIJKE_BEVEILIGINGSBESLISSING`,
`ADMINISTRATIEVE_BEROEPSBESLISSING`, `GERECHTELIJKE_BEROEPSBESLISSING`, `ADMINISTRATIEF_BEROEP`,
`GERECHTELIJK_BEROEP`, `AFZONDERLIJKE_NOTARIELE_AKTE`.

## Bron

VHP-training *invoeren van maatregelen* (dia's 22–23, 37, 96–98, 111–133; demo's 3 en 4); schema
*Maatregelendossier* van de business (niet gevalideerd: *Behandeling door rechter*, *akte85§4*,
*beroepsbeslissing*).

## Open vragen

Geen.
