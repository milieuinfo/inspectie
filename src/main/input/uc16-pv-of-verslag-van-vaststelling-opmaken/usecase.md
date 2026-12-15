---
begin: [T13, T14, T21]
eind: [T14]
---

# UC16 — Pv of verslag van vaststelling opmaken

| | |
|---|---|
| Context | kantoor |
| Primaire actor | toezichthouder (TH1) |
| Andere actoren | HHM (nalezen, ondertekenen), parket (pv-nummer) |
| Trigger | een schending moet aan het parket of de beboetingsinstantie gemeld worden, of een waarschuwing is genegeerd |

Overzicht van de keten: [`analyse/use-cases.md`](../../../../analyse/use-cases.md).

## Doel

De vastgestelde feiten opnemen in een **proces-verbaal** (misdrijf, gericht aan het openbaar
ministerie, ook geldend als verslag van vaststelling) of een **verslag van vaststelling** (inbreuk of
normschending, gericht aan de beboetingsinstantie).

## Begintoestand

- **T13 controle afgesloten met schending** (nieuwe feiten → *aanvankelijk*; een feit dat blijft duren
  → *navolgend*, 1a), of
- **T21 termijn verstreken** van een waarschuwing (aanvankelijk pv in het dossier van de waarschuwing),
  of
- aanvullende inlichtingen over feiten in een bestaand handhavingsdossier (→ *navolgend*), of
- **T14 teruggestuurd** door de HHM (UC20): terug naar stap 9.

## Hoofdscenario

1. De toezichthouder kiest *maak pv* en het **type**: *aanvankelijk* of *navolgend* (`TypePvEnum`).
2. Hij kiest de **vermoedelijke overtreder(s)**. Het systeem toont alleen de vastgestelde feiten waarin
   zij de rol *vermoedelijke overtreder* hebben (beslisdocument, A19).
3. Hij **selecteert het stamdossier** en de **controles** (filter op stamdossier; info uit de controle:
   datum, start, einde, locatie, TH1, TH2). Bij ketentoezicht of erkenningen kunnen controles uit
   meerdere stamdossiers komen: bij ketentoezicht hangt elke transportcontrole aan de vervoerder, ook
   als het pv over de producent gaat.
4. Hij **omschrijft het pv kort**.
5. Het systeem **genereert het pv-nummer** (notitienummer), volgens de opbouw van het parket, die ook
   afhangt van de locatie van de controle (bv. `HV64.H1.0104-2026`).
6. Hij **selecteert de vastgestelde feiten** en hun vaststellingen (soort, omschrijving, belanghebbenden
   met rol en hoedanigheden, rechtsbrononderdelen, waarnemingen, stukken, notities). Het systeem stelt
   een tekst voor uit de omschrijvingen en rechtsbrononderdelen.
7. Bevat een inspectietype een analyseopdracht, dan **haalt het systeem de analyseresultaten op**.
8. Hij selecteert (optioneel) **themagegevens** en **stukken** (bijlagen).
9. Hij **bewerkt de tekst** (optioneel).
10. Hij **valideert het pv**: het systeem controleert de verplichte VHP-velden (zie *VHP*). Het
    **waarschuwt** (zonder te blokkeren) als een emissiepunt nog niet uit RIEPR of TOBE gekoppeld is
    (UC07, 4c; beslisdocument, A19).
11. Het systeem bepaalt of het een **pv** (minstens één misdrijf) of een **verslag van vaststelling**
    (alleen inbreuken en normschendingen) is.
12. Vanaf nu **liggen de opgenomen feiten vast**: soort, omschrijving, belanghebbenden en
    rechtsbrononderdelen wijzigen niet meer met een nieuwe vaststelling. Een ander oordeel later gaat
    als aanvullende inlichting in een navolgend pv of verslag van vaststelling (beslisdocument, A2 en
    A19).

## Alternatieve en uitzonderingsscenario's

- **1a. Navolgend**: de toezichthouder kiest het bestaande **handhavingsdossier**; het stuk bevat alleen
  aanvullende inlichtingen over feiten in dat dossier, **nooit nieuwe feiten**. Ook een feit dat blijft
  duren, gaat zo met een navolgend pv of verslag van vaststelling naar het bestaande dossier
  (beslisdocument, A2).
- **1b. Na een genegeerde waarschuwing**: *aanvankelijk*, in het handhavingsdossier van de waarschuwing,
  over dezelfde feiten.
- **1c. Navolgend besloten communicatie OM**: uitzonderlijk type, voor een stuk dat echt vertrouwelijk
  moet blijven (bv. een functiehouder met toegang tot de handhavingsbibliotheek is zelf vermoedelijke
  overtreder).
- **1d. Bestaand dossier**: een dossier over dezelfde feiten wordt niet opnieuw aangemaakt; het
  systeem zoekt het op bij het opladen (UC22, stap 1), in de dossiers waartoe we toegang hebben. Kent
  de toezichthouder een dossier van een andere entiteit (bv. de politie) waartoe we geen toegang
  hebben, dan vraagt hij toegang aan of maakt hij een eigen dossier (beslisdocument, A2 en C5).
- **2a. Erkenningen met belanghebbenden die niets met elkaar te maken hebben**: één controle levert
  **meerdere pv's** op, één per groep belanghebbenden die bij dezelfde vastgestelde feiten betrokken
  zijn, en dus meerdere handhavingsdossiers.
- **Correctie na het opladen**: alleen voor een echte vergissing (een typfout, een verkeerde datum),
  niet voor een ander oordeel, worden soort, omschrijving, datum en periode van een feit met een
  wijziging verbeterd. Staat een feit in het verkeerde dossier, dan wordt het verwijderd en opnieuw
  aangemaakt, alleen zolang er geen maatregelendossier aan hangt en het pv niet verstuurd is; anders
  volgt een navolgend pv (beslisdocument, A2).
- **Toezicht verhinderd**: altijd een pv mogelijk (art. 9, §3, laatste lid).

## Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| **T14 bestuursdocument opgemaakt** (soort *proces-verbaal* of *verslag van vaststelling*) | UC20 nalezen door de HHM |

## Gegevens

Pv of verslag van vaststelling (type aanvankelijk/navolgend, pv-nummer, korte omschrijving, tekst),
handhavingsdossier (nieuw of bestaand), vastgestelde feiten, belanghebbenden met rol, locaties,
rechtsbrononderdelen, stukken (bijlagen, themagegevens), analyseresultaten.

## Regelgeving

- Kaderdecreet, art. 9, §2: pv aan het openbaar ministerie met afschrift aan de beboetingsinstantie;
  verslag van vaststelling aan de beboetingsinstantie; een pv over misdrijven én inbreuken geldt ook als
  verslag van vaststelling. §3: administratief verslag. §4: bewijswaarde; afschrift aan de personen ten
  laste van wie het is opgesteld.
- Art. 10, §2: pv pas na een genegeerde waarschuwing, als er een waarschuwing was.
- Art. 16: vermelding van audiovisuele opnames in het pv.
- Art. 4, §1, 2°: elektronisch, gekwalificeerd ondertekend, in het digitaal klassement.

## VHP

Bij het opladen (UC22):

| Payload | Verplichte velden | Uit |
|---|---|---|
| `PostHandhavingsdossierDto` (aanvankelijk, nieuw dossier; niet na een waarschuwing en niet als het dossier al bestaat, 1d) | geen; `internNummerInspectiedienst` | ons dossiernummer |
| `PostBelanghebbendeDto` | INSZ of naam + identificatie; ondernemingsnummer; of `ovoCode` | belanghebbende |
| `PostVastgesteldFeitDto` | `handhavingsdossierId`, `omschrijving`, `soort`, `datumVaststelling` | vaststelling (UC09) |
| rollen bij het feit | `belanghebbendeId` | vermoedelijke overtreder, inspectiedienst; **parket alleen bij een pv**; beboetingsinstantie bij pv en verslag van vaststelling |
| `PostLocatieDto`, `PostRechtsbrononderdeelDto` | zie UC09 | vaststelling |
| `PostStukDtoV4` | `soort`, `typeBestuursdocument` (`PROCES_VERBAAL` of `VERSLAG_VAN_VASTSTELLING`), `inhoud`; `bewijsVaststelling.type` (`TypePvEnum`), `bewijsVaststelling.nummer` (pv-nummer) | dit document |
| `PostVastgesteldFeitStukDto` | `stukId` | koppeling stuk–feit |

## Bron

Userflow *pv opmaken*: "Maak PV → selecteer type PV → selecteer stamdossier → selecteer controles →
omschrijf PV kort → genereer PV-nr. → selecteer vaststellingen → inspectiecode bevat analyseopdracht? →
selecteer themagegevens, stukken → bewerk tekst → valideer PV → stuur naar HHM". Waarschuwing en
aanmaning uit deze flow zijn aparte use cases (UC15, UC18). Aanvankelijk/navolgend en het begin van een
handhavingsdossier: beslisdocument, A1 en A2.

## Open vragen

In het [beslisdocument](../../../../analyse/beslisdocument.md): A1, A2, A10, B10. Beslist: A19.
