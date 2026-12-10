# UC13 — Controleverslag opmaken

| | |
|---|---|
| Context | kantoor |
| Primaire actor | toezichthouder (TH1) |
| Andere actoren | — |
| Trigger | de toezichthouder kiest bij het afsluiten van een controle een verslag te maken |

Overzicht van de keten: [`analyse/use-cases.md`](../../../../analyse/use-cases.md).

## Doel

De vaststellingen en inlichtingen van een controle in een controleverslag vastleggen. **Optioneel**:
een controle hoeft geen verslag te hebben.

## Begintoestand

**T12 controle afgesloten zonder schending** of **T13 controle afgesloten met schending**.

## Hoofdscenario

1. Het systeem neemt de gegevens uit de controle over: datum, start, einde, locatie, toezichthouder 1 en
   2.
2. De toezichthouder omschrijft het controleverslag kort.
3. Hij selecteert (optioneel) **vaststellingen**, **actiepunten**, **themagegevens** en **stukken**.
4. Hij bewerkt de tekst (optioneel).
5. Het systeem genereert het controleverslag.

## Alternatieve en uitzonderingsscenario's

- **Met schending**: het controleverslag bevat dan alleen wat *niet* tot een schending leidde (art. 9,
  §2); de schendingen gaan in een waarschuwing, pv of verslag van vaststelling.
- **Dreigende schending**: komt als bevinding in het controleverslag, zo nodig met een raadgeving
  (UC14; beslisdocument, A1).

## Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| **T14 bestuursdocument opgemaakt** (soort *controleverslag*) | UC21 ondertekenen (geen nalezen door de HHM) |

## Gegevens

Controleverslag (inhoud, selectie van vaststellingen, actiepunten, themagegevens, stukken), gekoppeld
aan de controle en het stamdossier.

## Regelgeving

- Kaderdecreet, art. 9, §2, laatste lid: vaststellingen zonder schending *kunnen* in een controleverslag.
- Art. 4, §1, 2°: controleverslagen worden elektronisch opgemaakt, gekwalificeerd ondertekend en in het
  digitaal klassement bewaard.

## VHP

Opladen is **optioneel** (afspraak 9/12/2026; zie het beslisdocument, A7). Wordt het
opgeladen, dan als **los stuk** (`PostStukDtoV4`, `typeBestuursdocument` = `CONTROLEVERSLAG`), zonder
handhavingsdossier of vastgesteld feit.

## Bron

Userflow *controle registreren*: "genereer controleverslag? → selecteer info → omschrijf
controleverslag kort → selecteer vaststellingen, actiepunten, themagegevens, stukken (optioneel) →
genereer controleverslag → teken controleverslag". Notitie: "KVH zegt dat er een verslag moet zijn, maar
niet op VHP opgeladen".

## Open vragen

In het [beslisdocument](../../../../analyse/beslisdocument.md): A7.
