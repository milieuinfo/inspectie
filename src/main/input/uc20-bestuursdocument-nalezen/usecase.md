---
begin: [T14]
eind: [T14, T15]
---

# UC20 — Bestuursdocument nalezen

| | |
|---|---|
| Context | kantoor |
| Primaire actor | handhavingsmanager (HHM) |
| Andere actoren | toezichthouder (TH1, opsteller) |
| Trigger | de toezichthouder stuurt een opgemaakt bestuursdocument naar de HHM |

Overzicht van de keten: [`analyse/use-cases.md`](../../../../analyse/use-cases.md).

## Doel

Een bestuursdocument laten nakijken door de handhavingsmanager vóór het ondertekend wordt.

## Begintoestand

**T14 bestuursdocument opgemaakt**, van een soort die nalezen vraagt: waarschuwing, pv, verslag van
vaststelling, beslissing over publieke schade, bestuurlijke herstelbeslissing. Een controleverslag en
een schriftelijke raadgeving slaan deze use case over.

## Hoofdscenario

1. Het systeem plaatst het document in de werkvoorraad van de HHM (UC94).
2. De HHM leest het document en de onderliggende vaststellingen, stukken en VHP-velden.
3. De HHM **keurt goed**.

## Alternatieve en uitzonderingsscenario's

- **3a. Terugsturen**: de HHM stuurt het document terug met opmerkingen; de toezichthouder bewerkt de
  tekst opnieuw en valideert (terug naar de use case die het opmaakte, stap *bewerk tekst*).
- **3b. Kleine tekstuele wijzigingen** door de HHM zelf: toegelaten tot het moment van ondertekenen
  (flow: "tot op dit punt kunnen kleine tekstuele wijzigingen gemaakt worden").

## Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| **T15 bestuursdocument goedgekeurd** | UC21 ondertekenen |
| **T14 bestuursdocument opgemaakt** (teruggestuurd) | UC15, UC16, UC18 of UC19 (bewerken), daarna opnieuw UC20 |

## Gegevens

Status van het bestuursdocument, opmerkingen van de HHM, wie en wanneer goedgekeurd.

## Regelgeving

Geen specifieke bepaling; interne kwaliteitscontrole.

## VHP

Niet naar het VHP.

## Bron

Userflow *pv opmaken*: "valideer PV → stuur naar HHM → bewerk tekst (optioneel) → valideer PV". De
soorten die nagelezen worden: afspraak 9/12/2026.

## Open vragen

In het [beslisdocument](../../../../analyse/beslisdocument.md): A8.
