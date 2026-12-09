# UC05 — Terreincontrole starten

| | |
|---|---|
| Context | **terrein** (alleen mobiel: bedrijfsbezoek) |
| Primaire actor | toezichthouder (TH1) |
| Andere actoren | TH2, belanghebbende (aanwezig) |
| Trigger | de toezichthouder komt aan op de locatie |

Overzicht van de keten: [`analyse/use-cases.md`](../../../../analyse/use-cases.md).

## Doel

Het bedrijfsbezoek openen: vastleggen wie, wanneer, waar en voor welke inspectietypes, zodat
waarnemingen en vaststellingen aan deze controle hangen.

## Begintoestand

Eén van:
- **T02 controle gepland** of **T03 controle voorbereid** of **T04 monstername voorbereid**: gegevens
  uit de planning en voorbereiding worden voorgevuld;
- **geen**: een **ad-hoccontrole** (bv. bij toeval vastgesteld, of een vrachtwagen bij ketentoezicht).

## Hoofdscenario

1. De toezichthouder kiest *registreer controle*: hij **selecteert een geplande controle** of
   **registreert een nieuwe**.
2. Hij **bevestigt de toezichthouder(s)**. Meerdere mogelijk; standaard: de ingelogde gebruiker + de
   planning, of de vorige invoer.
3. Hij **bevestigt de inspectietype(s)**. Standaard: de planning of de vorige inspectie.
4. Het systeem **registreert de starttijd**: standaard nu (tijdstempel van het toestel).
5. Het systeem **registreert de locatie**: standaard de locatie van het mobiele toestel; suggesties uit
   het stamdossier. Optioneel op een kaart.
6. De toezichthouder koppelt de **aanwezige of betrokken belanghebbenden** met hun hoedanigheid
   (standaard uit het stamdossier). Deze lijst is de standaard voor de vaststellingen (UC09).
7. Het systeem opent de controle.

## Alternatieve en uitzonderingsscenario's

- **1a. Ad hoc, geen stamdossier**: de toezichthouder kiest of maakt het stamdossier ter plaatse
  (rechtspersoon, natuurlijke persoon of perceel), zoals in UC01, stap 2a.
- **1b. Ketentoezicht**: elke vrachtwagen of transport is een **aparte controle** (flow: "voor ons part
  aparte controle"); belanghebbenden van verschillende stamdossiers kunnen aan één controle hangen.
- **5a. Meerdere locaties** (bv. geurcontrole langs een route): extra locaties worden later per
  waarneming of vaststelling gekoppeld.
- **Toezicht verhinderd**: de toezichthouder kan een vaststelling registreren (UC09) en een pv opmaken
  (Kaderdecreet, art. 9, §3 en art. 104) of een stakingsbevel bij verhindering nemen (art. 102,
  UC18).

## Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| **T05 controle gestart** | UC07 inspectietype afhandelen, UC08 monstername uitvoeren, UC09 vaststelling registreren |

## Gegevens

Controle (soort *terrein*, starttijd, locatie, status *open*), toezichthouders, inspectietypes,
belanghebbenden met hoedanigheid, stamdossier.

## Regelgeving

- Kaderdecreet, art. 11 (medewerking, inlichtingen vorderen), art. 13 (identiteit opnemen), art. 15
  (vaststellingen ter plaatse, monsters, metingen).
- Seveso-samenwerkingsakkoord, art. 31–33: inspecties van Seveso-inrichtingen.

## VHP

Niet naar het VHP.

## Bron

Userflow *controle registreren* (samengevoegd): "Selecteer bestaande controle OF registreer nieuwe
controle → Bevestig toezichthouder(s) → Bevestig inspectietype(s) → Registreer starttijd → Registreer
locatie", met de standaardwaarden uit de notities.

## Open vragen

Geen.
