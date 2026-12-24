# UC19 — Herstelbeslissing nemen (herwerkt voorstel)

Herwerking van `inspectie/src/main/input/uc19-herstelbeslissing-nemen/usecase.md` voor tabblad 4
(bestuurlijk herstel) van `Use flow handhavingstraject PV tot afsluiten_To Be.drawio`. Nieuw ten
opzichte van de huidige UC19: de keuze tussen **feitelijk herstel** en **financieel equivalent**,
het onderscheid tussen **herstelbevel** en **bestuursdwang** (zoals in UC33), en wat er gebeurt als
een herstelbevel niet wordt nageleefd (**dwangsom** of **bestuursdwang**). Status: **voorstel**, nog
niet doorgevoerd in de inspectie-repo.

| | |
|---|---|
| Context | kantoor |
| Primaire actor | toezichthouder als herstelinstantie (TH1) |
| Andere actoren | HHM (nalezen, ondertekenen), adressant (verweer, hoorzitting; voert een herstelbevel zelf uit), aannemer (voert bestuursdwang mee uit, optioneel) |
| Trigger | de herstelprocedure is gestart (UC18-B) en de termijn voor het verweer is voorbij of het verweer en de hoorzitting zijn afgerond |

Begin: **T17 geregistreerd in het VHP** van de kennisgeving van het voornemen (UC18-B), met een
geslaagde kennisgeving. Eind: **T14 bestuursdocument opgemaakt** (soort *bestuurlijke
herstelbeslissing*).

## Doel

Binnen 180 dagen na de kennisgeving een bestuurlijke herstelbeslissing nemen die de publieke schade
integraal laat herstellen: feitelijk waar het kan, bij financieel equivalent waar het niet kan
(art. 48), opgelegd met een herstelbevel of uitgevoerd met bestuursdwang (art. 52).

## Drie keuzes in de beslissing

De toezichthouder maakt drie keuzes. Het systeem stelt telkens een standaard voor (uit de
kennisgeving van het voornemen en het instrument van de business); hij past alleen aan wat afwijkt.

**1. Welk herstel?** (art. 48)

| Herstel | Wanneer | Inhoud |
|---|---|---|
| **feitelijk herstel** | standaard: de schade kan feitelijk hersteld worden | volledige of gedeeltelijke terugkeer naar de referentietoestand, of een kennelijk gelijkwaardige toestand |
| **financieel equivalent** | voor zover feitelijk herstel niet realiseerbaar is, kennelijk onevenredig met de publieke verliezen, of kennelijk onevenredige schade toebrengt aan de overtreder of derden | een bedrag gelijk aan de monetaire waardering van de schade die onhersteld blijft; voor RO een forfait (OHB bijlage 4), dat de herstelinstantie kan verminderen of vermeerderen bij een kennelijke wanverhouding |
| **combinatie** | een deel kan feitelijk hersteld worden, de rest niet | feitelijk herstel voor het ene deel, financieel equivalent voor het onherstelde deel |

Daarnaast kunnen **inperkende maatregelen** (zolang nodig om het herstel veilig te stellen,
art. 48, §4) en de **kosten om de maatregelen te bepalen** (art. 52) opgelegd worden.

**2. Wie voert uit?** (art. 52)

| | **Herstelbevel** | **Bestuursdwang** |
|---|---|---|
| Wie voert uit | de overtreder, zelf, binnen een **hersteltermijn**, en hij levert het bewijs | de herstelinstantie, onmiddellijk en ambtshalve, in de plaats en op kosten van de overtreder |
| Wanneer | standaard | buiten een herstelbevel alleen als het herstel door de urgentie of de aard ervan niet aan de overtreder kan worden overgelaten en alleen door de herstelinstantie kan worden gerealiseerd |
| Financieel equivalent | ja: de betaling is de herstelmaatregel, met een betalingstermijn | nee: een betaling kan niet ambtshalve uitgevoerd worden |
| Opvolging | melding van uitvoering (UC25), beoordeling en attest (UC36) | registratie van de uitgevoerde handelingen en de kosten (zie open punten) |

**3. Wat als het herstelbevel niet wordt nageleefd?** (art. 52, laatste zin)

| Gevolg | Kan bij | Kan niet bij |
|---|---|---|
| **dwangsom** (bedrag ineens, per tijdseenheid of per overtreding; voor het geheel of per maatregel) | feitelijk herstel, inperkende maatregelen | **financieel equivalent** en andere betalingen: een dwangsom kan niet slaan op de betaling van geldsommen |
| **bestuursdwang** (de herstelinstantie voert alsnog zelf uit) | feitelijk herstel, inperkende maatregelen | financieel equivalent |
| beide | ja, als het instrument dat voorziet (bv. *herstelbevel met dwangsom en bestuursdwang*) | — |

Een niet-betaald financieel equivalent wordt ingevorderd met de uitvoerbaar gewaarmerkte beslissing
als titel (art. 70; UC26), niet met een dwangsom.

## Hoofdscenario

1. Het systeem maakt per adressant het **hersteldossier**, met de stukken van de herstelprocedure.
   De toezichthouder kiest per adressant welke stukken meegaan, of dezelfde voor allemaal.
2. Hij registreert het **schriftelijk verweer** (datum, stuk) en, als de adressant erom vroeg, de
   **hoorzitting** (datum aanvraag, datum, plaats of videoverbinding, verslag of opname). Beide zijn
   optioneel (art. 53).
3. Hij kiest het **herstel**: feitelijk herstel, financieel equivalent of een combinatie (keuze 1).
   Bij financieel equivalent stelt het systeem voor RO het forfait voor; hij noteert kort waarom
   feitelijk herstel niet kan (een van de drie gronden van art. 48, §2).
4. Hij kiest de **vorm**: herstelbevel of bestuursdwang (keuze 2), en het **instrument** van de
   business (bv. *herstelbevel met dwangsom*, *herstelbevel met inperkende maatregelen*,
   *bestuursdwang herstel*). Het instrument zet de standaardwaarden.
5. Hij formuleert de **maatregelen** als actiepunten met een **hersteltermijn**, gefaseerd waar
   nodig, en bij financieel equivalent het **bedrag** met een **betalingstermijn** en de manier van
   betalen (art. 54, 5°).
6. Bij een herstelbevel kiest hij het **gevolg bij niet-naleving** (keuze 3): dwangsom (bedrag en
   wijze), bestuursdwang of beide. Het systeem zet de dwangsom niet op actiepunten met een betaling.
7. Hij vult de **kosten** in om de maatregelen te bepalen, en een eventuele waarborg.
8. Het systeem genereert de bestuurlijke herstelbeslissing met de herstelinstantie als
   beslissingsinstantie. Het neemt standaard op wat art. 54 vraagt: de motieven, de maatregelen,
   de kosten, de hersteltermijnen, de **beroepsmogelijkheden** (beroep bij de minister binnen 20
   dagen) en de manier waarop bedragen betaald worden.

## Alternatieve en uitzonderingsscenario's

- **Geen maatregelen**: na verweer of hoorzitting beslist de toezichthouder dat er geen herstel wordt
  opgelegd. Het systeem genereert een beslissing *geen maatregelen*, met de motieven.
- **4a. Bestuursdwang zonder herstelbevel**: het systeem vraagt kort waarom het herstel niet aan de
  overtreder kan worden overgelaten (urgentie of aard; art. 52). De maatregelen zijn dan de
  handelingen die de herstelinstantie (laat) uitvoert, met de geraamde kosten, zoals in UC33.
- **Meerdere adressanten**: één beslissing per hersteldossier. Het systeem neemt de keuzes van de
  eerste adressant over voor de volgende; de toezichthouder past alleen aan wat verschilt (bv. een
  andere verdeling van de kosten).
- **Termijn overschreden**: de herstelinstantie beslist binnen 180 dagen na de kennisgeving
  (art. 54); UC24 bewaakt die termijn en signaleert tijdig.
- **Advies gevraagd**: wordt vóór de beslissing advies gevraagd (bv. aan de Vlaamse herstelraad),
  dan komt het als stuk in het hersteldossier.
- **Beroepsbeslissing**: na een vervolgstap *beroep aangetekend* (UC26) registreert de
  herstelinstantie de beslissing van de minister in UC30, met *bevestiging* of *aanpassing*.

## Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| **T14 bestuursdocument opgemaakt** (soort *bestuurlijke herstelbeslissing*) | UC20 nalezen; UC21 ondertekenen; UC22 opladen en uitvoerbaar waarmerken; UC23 betekenen. Daarna UC24 (termijnen), UC25 en UC36 (uitvoering), UC35 (dwangsom) |

## Gegevens

Hersteldossier (adressant, stukken), schriftelijk verweer (datum, stuk), hoorzitting (datum
aanvraag, datum, plaats, verslag of opname), herstelbeslissing (datum, beslissingsinstantie, motieven,
instrument), herstel (feitelijk, financieel equivalent, combinatie; grond waarom feitelijk herstel
niet kan), vorm (herstelbevel of bestuursdwang), maatregelen als actiepunten (soort, omschrijving,
hersteltermijn, fase), financieel equivalent (bedrag, forfait, betalingstermijn, betaalwijze),
inperkende maatregelen, gevolg bij niet-naleving (dwangsom: bedrag en wijze; bestuursdwang), kosten,
waarborg, beroepsmogelijkheden.

## Regelgeving

KVH art. 48 (integraal herstel: feitelijk of bij financieel equivalent; gronden; inperkende
maatregelen), art. 52 (herstelbevel of bestuursdwang; bestuursdwang buiten een herstelbevel;
dwangsom niet op geldsommen), art. 53 (verweer en hoorzitting), art. 54 (beslissing binnen 180 dagen
en verplichte vermeldingen), art. 70 (uitvoerbaar waarmerken, betekening), art. 98 en OHB art. 14
(beroep bij de minister); OHB bijlage 4 (forfaits RO).

## VHP

| Payload | Verplichte velden |
|---|---|
| `PostHersteldossierDtoV2` | `herstelprocedureId`, `adressantId`, `stukIds` |
| `PostHersteldossierBeslissingDto` | `type` (herstelbevel, bestuursdwang, geen maatregelen), `beslissingsinstantie`, `datumBeslissing`, `dwangsom.aanwezig`, `stukId` |
| `PostSchriftelijkVerweerDto` | `datum`, `stukId` |
| `PostHoorzittingDtoV2` | geen verplichte velden |

De soort maatregel (feitelijk herstel volledig, gelijkwaardig of gedeeltelijk, financieel herstel,
inperkend) volgt `SoortMaatregelEnum` van het VHP, zoals in UC18.

## Open punten

Deze punten horen in `inspectie/analyse/beslisdocument.md`:

1. Bestuursdwang: registreert DBS de uitgevoerde handelingen en kosten (zoals bij UC33), of valt dat
   met de ambtshalve uitvoering buiten de scope (beslisdocument, 10/12/2026)?
2. Blijft "herstelbevel steeds met dwangsom" de werkwijze (V9), zodat het systeem de dwangsom
   standaard aanzet bij feitelijk herstel?
3. Moet de grond waarom feitelijk herstel niet kan (art. 48, §2) verplicht ingevuld worden bij een
   financieel equivalent, of volstaat de motivering in de tekst?
