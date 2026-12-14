---
begin: [T17, T20]
eind: [T19, T20]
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

1. Het systeem stelt de **ontvangers** voor:
   - de **vermoedelijke overtreder(s)** of adressanten (standaard aangevinkt);
   - het **parket** bij een pv; de **beboetingsinstantie** bij een pv en een verslag van vaststelling;
   - de **externe entiteiten** die de toezichthouder kiest uit een lijst van overheden met OVO-code
     (VMM, OVAM, gemeente, …).
2. Het systeem past de **regel voor ontvangers** toe: een belanghebbende ontvangt het stuk alleen als hij
   betrokken is bij minstens één vastgesteld feit in dat stuk. Overheden vallen buiten die regel.
3. De toezichthouder controleert per ontvanger het adres en de verzendoptie (eBox, papier of beide).
4. Het systeem zorgt dat elke ontvanger als **belanghebbende in het VHP** staat; een externe entiteit wordt
   aangemaakt als overheidsdienst (OVO-code), **niet** gekoppeld aan het vastgesteld feit.
5. Het systeem verstuurt de **kennisgeving** (`POST /aansluiter/v2/kennisgevingen`, met de `stukIds` en
   per ontvanger de `belanghebbendeId` en verzendoptie).
6. Het systeem **volgt per ontvanger** de status op: in behandeling, geslaagd, gefaald; bezorging (eBox
   gelezen, bpost afgeleverd of teruggestuurd), tijdstip verstuurd, datum ontvangstbevestiging.
7. Bij **geslaagd**: het systeem bewaart het ontvangstbewijs en berekent per ontvanger de **einddatum** van
   de actiepunten (UC24).

## Alternatieve en uitzonderingsscenario's

- **6a. Gefaald** (adres onvolledig of onbekend, fout bij de documentendienst, te veel of te grote
  stukken): het systeem maakt een taak; de toezichthouder past adres of verzendoptie aan en verstuurt
  opnieuw. Er loopt geen termijn voor die ontvanger.
- **Geen kennisgeving nodig** (bv. een opgeladen controleverslag): de keten stopt na UC22.

## Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| **T19 kennisgeving geslaagd** (per ontvanger; termijn loopt) | UC24 termijnen bewaken |
| **T20 kennisgeving mislukt** (per ontvanger, met taak) | UC23 opnieuw versturen |

## Gegevens

Kennisgeving (VHP-id), ontvangers (belanghebbende, verzendoptie, adres), status per ontvanger,
ontvangstbewijs, tijdstippen.

## Regelgeving

- Kaderdecreet, art. 7: termijnen lopen vanaf de dag na het feit dat ze doet beginnen; kennisgevingen die
  een vervaltermijn doen lopen, gebeuren met een beveiligde zending; een aangetekende brief wordt geacht
  ontvangen te zijn op de derde werkdag na afgifte.
- Art. 9, §2 en §4: pv aan het openbaar ministerie, afschrift aan de beboetingsinstantie; verslag van
  vaststelling aan de beboetingsinstantie; afschrift aan wie het ten laste is opgesteld.
- Art. 10, §2: afschrift van een waarschuwing aan de overheden die de Vlaamse Regering aanwijst.

## VHP

`PostKennisgevingDto` (`stukIds`, `kennisgevingBelanghebbenden` met `belanghebbendeId`, verzendoptie,
adressen); opvolgen met `GetKennisgevingDto` en de notificatie *KENNISGEVING_GEFAALD* (UC27);
ontvangstbewijs via de kennisgeving-module.

## Bron

Userflow *pv opmaken*: "selecteer ontvangers (belanghebbenden (hoedanigheid), entiteiten VMM, OVAM
(OVO-code), gerecht)", "Maak melding PV externe entiteiten". De flow zei dat het VHP niet naar externe
entiteiten verstuurt; op 9/12/2026 is afgesproken dat ook externe entiteiten een kennisgeving via het VHP
krijgen. Opvolging per ontvanger: `vhp-afstemming.md` §1 (stuk).

## Open vragen

In het [beslisdocument](../../../../analyse/beslisdocument.md): A9, A10.
