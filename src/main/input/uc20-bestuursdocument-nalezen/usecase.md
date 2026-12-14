---
begin: [T14]
eind: [T14, T15]
---

# UC20 — Bestuursdocument nalezen

| | |
|---|---|
| Context | kantoor |
| Primaire actor | handhavingsmanager (HHM): een lid van de ondertekengroep van de dienst |
| Andere actoren | toezichthouder (TH1, opsteller) |
| Trigger | de toezichthouder stuurt een opgemaakt bestuursdocument naar de HHM |

Overzicht van de keten: [`analyse/use-cases.md`](../../../../analyse/use-cases.md).

## Doel

Een bestuursdocument laten nakijken door de handhavingsmanager vóór het ondertekend wordt.

## Begintoestand

**T14 bestuursdocument opgemaakt**, van een soort die nalezen vraagt: waarschuwing, pv, verslag van
vaststelling, beslissing over publieke schade, bestuurlijke herstelbeslissing, bekrachtigingsbeslissing.
Een controleverslag, een schriftelijke raadgeving en een uitvoerbaar te waarmerken beslissing (UC22)
slaan deze use case over.

## Hoofdscenario

1. Het systeem plaatst het document in de werkvoorraad van de HHM's van de dienst (UC94): elk lid van
   de ondertekengroep van de dienst kan het nalezen, zodat een afwezige HHM niets tegenhoudt (UC21). Bij
   een wettelijke termijn toont de werkvoorraad de uiterste datum: een bekrachtiging binnen veertien
   dagen na de beveiligingsbeslissing (Kaderdecreet, art. 67, §2), de schriftelijke bevestiging van een
   mondelinge beveiligingsbeslissing binnen vijf werkdagen (art. 67, §1).
2. De HHM leest het document en de onderliggende vaststellingen, stukken en VHP-velden.
3. De HHM **keurt goed**.

## Alternatieve en uitzonderingsscenario's

- **3a. Terugsturen**: de HHM stuurt het document terug met opmerkingen; de toezichthouder bewerkt de
  tekst opnieuw en valideert (terug naar de use case die het opmaakte, stap *bewerk tekst*).
- **3b. Kleine tekstuele wijzigingen** door de HHM zelf: toegelaten tot het moment van ondertekenen
  (flow: "tot op dit punt kunnen kleine tekstuele wijzigingen gemaakt worden"). Het systeem toont TH1
  die wijzigingen vóór hij ondertekent (UC21), en bewaart wie wat wijzigde.

## Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| **T15 bestuursdocument goedgekeurd** | UC21 ondertekenen |
| **T14 bestuursdocument opgemaakt** (teruggestuurd) | UC15, UC16, UC18, UC19 of UC29 (bewerken), daarna opnieuw UC20 |

## Gegevens

Status van het bestuursdocument, opmerkingen van de HHM, wijzigingen door de HHM, wie en wanneer
goedgekeurd.

## Regelgeving

Het nalezen zelf is een interne kwaliteitscontrole. De uiterste datums in de werkvoorraad komen uit het
Kaderdecreet, art. 67, §1 en §2.

## VHP

Niet naar het VHP.

## Bron

Userflow *pv opmaken*: "valideer PV → stuur naar HHM → bewerk tekst (optioneel) → valideer PV". De
soorten die nagelezen worden: afspraak 9/12/2026. Ondertekengroep en uiterste datums: toets van
14/12/2026.

## Open vragen

In het [beslisdocument](../../../../analyse/beslisdocument.md): A8.
