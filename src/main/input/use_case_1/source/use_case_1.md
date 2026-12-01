# Use case 1: geplande milieu-inspectie bij een galvanisatiebedrijf met een overschrijding van de lozingsnorm voor nikkel

**Status:** geconstrueerde use case, ter demonstratie van de kit en van de validatieserver. Het
verloop volgt het Kaderdecreet Vlaamse Handhaving van 14 juli 2023 (verder *KVH*) en titel XVI
*Milieuhandhaving* van het DABM. **Bedrijf, personen, plaatsen, nummers, meetwaarden en
vergunningsvoorwaarden zijn fictief.** Wat niet uit die twee teksten komt (VLAREM, het integraal
milieujaarverslag, de inbreukenlijst), staat onder *Aannames* en moet de business bevestigen.

Bronnen (in `analyse/bronnen/regelgeving/`):

- KVH, geconsolideerd op 30/11/2026: <https://www.ejustice.just.fgov.be/eli/decreet/2023/07/14/2023044829/justel>
- DABM, geconsolideerd op 30/11/2026: <https://www.ejustice.just.fgov.be/eli/decreet/1995/04/05/1995035716/justel>

Het KVH geldt voor de milieuregelgeving door DABM art. 16.1.1, §2. De cursieve termen zijn
begrippen uit de thesaurus (`inspectie_thesaurus`).

---

## 1. Samenvatting

Een *toezichthouder* van een *Vlaamse inspectiedienst* voert op 10 maart 2026 een geplande
terreincontrole uit bij *Oppervlaktebehandeling Fictief NV*. Die exploiteert een galvanisatielijn
en loost gezuiverd bedrijfsafvalwater via één lozingspunt in een waterloop. De toezichthouder:

1. bereidt de controle voor met de vergunning, de lozingsvoorwaarden en de gerapporteerde
   zelfcontroles;
2. stelt ter plaatse vast dat een bypass rond de ionenwisselaar van de waterzuivering open staat,
   meet pH en temperatuur, neemt een staal van het afvalwater en laat een tegenstaal achter;
3. vraagt het meetregister op en stelt vast dat de zelfcontroles van drie maanden ontbreken.

De analyse geeft 1,84 mg/L nikkel tegenover een vergunde grenswaarde van 0,5 mg/L. Daarna volgen:

- een *waarschuwing* voor de ontbrekende zelfcontroles, die de exploitant tijdig regulariseert;
- een bestuurlijk beveiligingsbevel om de bypass te sluiten, dat een *herstelinstantie* bekrachtigt;
- een proces-verbaal voor een vermoedelijk *misdrijf* (een emissie in strijd met een
  *milieuvoorschrift*), gericht aan het openbaar ministerie, met een afschrift voor de
  *beboetingsinstantie*;
- een opvolgende controle met een nieuw staal, die afsluit met een controleverslag;
- de bestuurlijke vervolging, die eindigt met een *sanctiebeslissing*: een alternatieve
  bestuurlijke geldboete.

Het datavoorbeeld concentreert zich op **één uitvoering**: de controle van 10 maart 2026 met haar
metingen, staal en vaststellingen. De latere stappen zijn de context waarvoor die gegevens dienen.
Ze worden in hetzelfde dossier beschreven, maar kunnen later aparte use cases worden.

---

## 2. Betrokkenen

| Rol (thesaurus of regelgeving) | In deze use case | Rechtsgrond |
|---|---|---|
| *exploitant* | Oppervlaktebehandeling Fictief NV (rechtspersoon, ondernemingsnummer fictief) | DABM art. 5.1.1, 4° |
| vertegenwoordiger van de exploitant | de milieucoördinator (natuurlijke persoon, fictief), aanwezig bij de controle | KVH art. 11 (medewerking) |
| *toezichthouder* | toezichthouder T1 van de *Vlaamse inspectiedienst*, beëdigd, met legitimatiebewijs, hoedanigheid van agent van gerechtelijke politie | KVH art. 8 |
| *Vlaamse inspectiedienst* | de entiteit van de Vlaamse overheid die bevoegd is voor milieuhandhaving | KVH art. 2, 31° |
| deskundige (bijstand) | het erkende laboratorium *Labo Fictief* dat het staal analyseert | KVH art. 11, derde lid, 2°; art. 15, §3 |
| *herstelinstantie* | een aangewezen personeelslid van het departement | KVH art. 2, 15°; DABM art. 16.1.3, §1 |
| *beboetingsinstantie* | aangewezen personeelsleden van de Vlaamse overheid | KVH art. 2, 3°; DABM art. 16.1.3, §2 |
| openbaar ministerie | de procureur des Konings van het arrondissement | KVH art. 9, §2; art. 38 |
| beheerder van de registers | de entiteit die bevoegd is voor Justitie en Handhaving | KVH art. 4, 77, 81 |

---

## 3. Voorwerp van de controle

| Gegeven | Waarde (fictief) | Herkomst |
|---|---|---|
| exploitatie | galvanisatiebedrijf, één vestigingseenheid in een industriezone | omgevingsloket, VKBO |
| *ingedeelde inrichting of activiteit* | oppervlaktebehandeling van metalen, met lozing van bedrijfsafvalwater; klasse 1 | omgevingsvergunning |
| vergunning | omgevingsvergunning OMV_2021000000 (fictief), geldig van 2021-06-01 tot onbepaalde duur | omgevingsloket |
| installaties | galvanisatielijn GL1; afvalwaterzuiveringsinstallatie AWZI1 (neutralisatie, bezinking, ionenwisselaar) | vergunning, terrein |
| emissiepunt | lozingspunt LP1, bedrijfsafvalwater naar een waterloop, controleputje net vóór de lozing | vergunning (RIEPR: emissiepunt) |
| *milieuvoorschriften* (bijzondere voorwaarden van de vergunning, fictief) | nikkel ≤ 0,5 mg/L; zink ≤ 2 mg/L; pH tussen 6,5 en 9,5; temperatuur ≤ 30 °C; maandelijkse zelfcontrole van nikkel en zink door een erkend labo; meetregister ter plaatse | vergunning; DABM art. 16.1.2, 7° |
| maximaal debiet | 50 m³/dag | vergunning |

---

## 4. Aanleiding

- **Type:** proactief. **Reden:** geplande controle (waarden uit het domeinmodel).
- De controle hoort bij het handhavingsprogramma van 2026 voor bedrijven met lozingen van zware
  metalen. Zo'n programma concretiseert de algemene beleidslijnen van de Vlaamse Regering
  (KVH art. 76).
- Het inspectiedossier INSP-2026-0042 (fictief) wordt geopend op 2026-02-16.

---

## 5. Verloop

Tijden in lokale tijd (Europe/Brussels): `+01:00` tot 29 maart 2026, daarna `+02:00`.

### 5.1 Voorbereiding (administratieve controle), 2026-02-16 tot 2026-03-09

| Stap | Handeling | Input | Output | Rechtsgrond |
|---|---|---|---|---|
| V1 | dossier openen, aanleiding registreren | handhavingsprogramma 2026 | inspectiedossier, aanleiding | KVH art. 76 |
| V2 | vergunning en voorwaarden opvragen | omgevingsloket: vergunning, IIOA, rubrieken, voorwaarden, lozingspunt | overzicht van de vergunde toestand | — |
| V3 | gerapporteerde emissies en zelfcontroles opvragen | integraal milieujaarverslag 2024 (vracht nikkel 2024: 3,9 kg/jaar), zelfcontroleresultaten t.e.m. september 2025 | lijst van de te controleren parameters | aanname, zie §10 |
| V4 | historiek nagaan | maatregelenregister, bestuurlijk sanctieregister: geen eerdere beslissingen | historiek van schendingen: leeg | KVH art. 77, 81 |
| V5 | staalname plannen | bijstand van een erkend labo, flessen en conservering voor metalen | analyseopdracht A-2026-0311 (fictief) | KVH art. 11; art. 15, §3 |

### 5.2 Terreincontrole, 2026-03-10

| Stap | Tijd | Handeling | Afgenomen of gecapteerd | Rechtsgrond |
|---|---|---|---|---|
| T1 | 09:05 | onaangekondigde betreding van de bedrijfsruimten, met inachtneming van de veiligheidsprocedures; legitimatiebewijs getoond | begin van de controle | KVH art. 18, §1; art. 8, §5 |
| T2 | 09:10 | identiteit van de aanwezige vertegenwoordiger opgenomen | identiteit, functie | KVH art. 13 |
| T3 | 09:20–10:00 | rondgang langs GL1 en AWZI1. Vaststelling: de bypassleiding rond de ionenwisselaar staat open, het spoelwater gaat rechtstreeks naar de bezinker; volgens de vertegenwoordiger is de ionenwisselaar sinds eind december 2025 defect | vaststelling 1; 6 foto's met camera CAM-07, opname van 09:32 tot 09:41; verklaring van de vertegenwoordiger | KVH art. 15, §1, 1°; art. 16; art. 11 |
| T4 | 10:05 | stand van de debietmeter op LP1 afgelezen | debietmeter DM-LP1: 34,8 m³ in de laatste 24 uur | KVH art. 15, §1, 2° |
| T5 | 10:15 | metingen ter plaatse in het controleputje van LP1 | pH 8,2 (draagbare pH-meter PH-12); temperatuur 21,4 °C (dezelfde sonde) | KVH art. 15, §1, 2° |
| T6 | 10:20 | steekmonster van het afvalwater in het controleputje, met een tegenstaal voor de exploitant | staal S-2026-0311-01; tegenstaal S-2026-0311-01T aan de exploitant; schriftelijk bewijs van staalname afgegeven | KVH art. 15, §1, 2°; §1, tweede lid; §3 |
| T7 | 10:40 | meetregister en zelfcontroleresultaten 2025–2026 opgevraagd en ter plaatse ingezien; kopie genomen | kopie van het meetregister. Vaststelling 2: geen zelfcontrole in december 2025, januari en februari 2026 | KVH art. 14, §1–§3 |
| T8 | 11:00 | raadgeving: het spoelwater opvangen in de buffertank tot de ionenwisselaar hersteld is | raadgeving | KVH art. 10, §1 |
| T9 | 11:10 | *waarschuwing* voor vaststelling 2, met de vraag om binnen 30 dagen de ontbrekende zelfcontroles te laten uitvoeren en de resultaten te bezorgen | waarschuwing, met termijn tot 2026-04-09 | KVH art. 10, §2 |
| T10 | 11:20 | einde van de controle | einde van de controle | — |

### 5.3 Analyse van het staal, 2026-03-10 tot 2026-03-24

| Staal | Parameter | Resultaat | Grenswaarde | Labo, methode | Datum resultaat |
|---|---|---|---|---|---|
| S-2026-0311-01 | nikkel (totaal) | 1,84 mg/L | ≤ 0,5 mg/L | Labo Fictief, ICP-OES | 2026-03-24 |
| S-2026-0311-01 | zink (totaal) | 1,12 mg/L | ≤ 2 mg/L | Labo Fictief, ICP-OES | 2026-03-24 |
| S-2026-0311-01T (tegenstaal) | nikkel (totaal) | 1,79 mg/L | ≤ 0,5 mg/L | labo van de exploitant, erkend | 2026-03-27 |

De toezichthouder **schat de dagvracht** nikkel uit het debiet en de concentratie:
34,8 m³/dag × 1,84 g/m³ = **64 g/dag**. Bij een volledig jaar is dat veel meer dan de
gerapporteerde 3,9 kg/jaar, maar de periode van de overschrijding is niet gekend (sinds eind
december 2025, volgens de verklaring).

### 5.4 Opvolging

| Stap | Datum | Wie | Handeling | Output | Rechtsgrond |
|---|---|---|---|---|---|
| O1 | 2026-03-25 | toezichthouder | de exploitant horen (videoconferentie) en een **bestuurlijk beveiligingsbevel** geven: de bypass sluiten en verzegelen, en het spoelwater opvangen in de buffertank tot de ionenwisselaar hersteld is; termijn: 2 dagen; dwangsom van 500 euro per dag vertraging | bestuurlijke beveiligingsbeslissing, met beveiligde zending | KVH art. 63, §2, 1°; art. 65, §3; art. 67, §1; art. 2, 9° |
| O2 | 2026-04-02 | herstelinstantie | het beveiligingsbevel bekrachtigen (binnen 14 dagen); afschrift binnen 2 werkdagen | bekrachtigingsbeslissing | KVH art. 67, §2 |
| O3 | 2026-04-03 | exploitant | ontbrekende zelfcontroles regulariseren: staalname en analyses bezorgd | *administratieve regularisatie* binnen de termijn; daarom geen proces-verbaal of verslag van vaststelling voor vaststelling 2 | KVH art. 10, §2; art. 2, 1° |
| O4 | 2026-04-08 | toezichthouder | **proces-verbaal** opstellen voor vaststelling 1: vermoedelijk misdrijf, een emissie van stoffen in water in strijd met een milieuvoorschrift; aan het openbaar ministerie, met een afschrift voor de beboetingsinstantie en de herstelinstantie | proces-verbaal PV-2026-0042-01 (fictief), elektronisch gekwalificeerd ondertekend, in het digitaal klassement | KVH art. 9, §1–§2, §5; art. 4, §1, 2°; DABM art. 16.6.2, §1 |
| O5 | 2026-04-20 | exploitant | melding van de uitvoering: ionenwisselaar hersteld, bypass gesloten; factuur van de herstelling en foto's | melding van uitvoering | KVH art. 72 |
| O6 | 2026-05-06 | toezichthouder | **opvolgende controle**: bypass gesloten; nieuw steekmonster S-2026-0506-01; nikkel 0,21 mg/L | controleverslag (geen nieuwe schending); **attest van uitvoering** van het beveiligingsbevel | KVH art. 9, §2, vierde lid; art. 72 |
| O7 | 2026-07-08 | — | het openbaar ministerie heeft binnen 3 maanden niet gemeld dat het het misdrijf strafrechtelijk afhandelt; dat staat gelijk met een seponering | — | KVH art. 38, §3 |
| O8 | 2026-07-20 | beboetingsinstantie | beslissing tot **bestuurlijke vervolging**; opname in het bestuurlijk sanctieregister | beslissing; *bestuurlijk sanctiedossier* | KVH art. 38, §2, 3°; art. 36; art. 77–78 |
| O9 | 2026-07-21 | beboetingsinstantie | kennisgeving aan de exploitant: feiten, juridische grondslag, 30 dagen voor schriftelijk verweer, digitale toegang tot het dossier | kennisgeving, met beveiligde zending | KVH art. 40 |
| O10 | 2026-08-14 | exploitant | schriftelijk verweer: defect toestel, snelle herstelling, geen eerdere feiten | verweer | KVH art. 40, §2, 1° |
| O11 | 2026-10-15 | beboetingsinstantie | **sanctiebeslissing** (binnen 180 dagen): alternatieve bestuurlijke geldboete van 12 000 euro; betalingstermijn 2 maanden; verzachtende omstandigheden gemotiveerd | sanctiebeslissing, opgenomen in het sanctieregister | KVH art. 41; art. 28; art. 31–32; art. 78, §1, 6° |

**Strafmaat ter controle:** voor een emissie door gebrek aan voorzorg of voorzichtigheid geldt een
geldboete van 100 tot 350 000 euro (DABM art. 16.6.2, §1, tweede lid). De alternatieve bestuurlijke
geldboete voor een rechtspersoon ligt dan tussen 50 en 175 000 euro (KVH art. 28, eerste lid).
Een emissie kan geen *inbreuk* zijn (DABM art. 16.6.6, §1, 1°): ze blijft een misdrijf, dat de
beboetingsinstantie bestuurlijk vervolgt.

---

## 6. Vaststellingen

| Nr. | Vaststelling | Bewijs | Kwalificatie | Gevolg |
|---|---|---|---|---|
| 1 | lozing van bedrijfsafvalwater met 1,84 mg/L nikkel, boven de grenswaarde van 0,5 mg/L, door een open bypass rond de ionenwisselaar | staal en analyse, tegenstaal, foto's, verklaring, debietmeting | vermoedelijk *misdrijf* (DABM art. 16.6.2) | beveiligingsbevel, proces-verbaal, bestuurlijke sanctie |
| 2 | geen zelfcontrole van december 2025 tot en met februari 2026 | kopie van het meetregister | schending van een milieuvoorschrift; *inbreuk* of misdrijf hangt af van de inbreukenlijst (DABM art. 16.6.6), zie §10 | waarschuwing, regularisatie |
| 3 | pH, temperatuur, zink en debiet binnen de vergunde waarden | metingen, analyse | *naleving* | opgenomen in het proces-verbaal |

Publieke schade (KVH art. 2, 24°): de onregelmatigheid (de lozing boven de norm) en het publiek
verlies voor de waterloop. Het feitelijke herstel bestaat uit een terugkeer naar de vergunde
toestand (KVH art. 48, §2). Er is geen aparte *publieke herstelmaatregel* opgelegd, omdat het
beveiligingsbevel volstond. Of herstel van de waterbodem nodig is, valt buiten deze use case.

---

## 7. Gegevens

### 7.1 Inputgegevens (vóór de controle)

| Gegeven | Bron | Gebruik |
|---|---|---|
| exploitant: naam, ondernemingsnummer, vestigingseenheid | VKBO | identificatie, adressering van beslissingen |
| vergunning, IIOA, rubrieken, klasse, installaties, lozingspunt | omgevingsloket | vergunde toestand, normen |
| bijzondere voorwaarden: grenswaarden, meetfrequentie | omgevingsvergunning | normen voor de vaststellingen |
| gerapporteerde jaarvracht nikkel | integraal milieujaarverslag | vergelijking met de geschatte vracht |
| zelfcontroleresultaten | rapportering van de exploitant | trend, ontbrekende metingen |
| eerdere maatregelen en sancties | maatregelenregister, sanctieregister | historiek, ernst en frequentie (KVH art. 31) |
| handhavingsprogramma | beleid | aanleiding |

### 7.2 Afgenomen en gemeten tijdens de controle

| Wat | Door | Op | Resultaat |
|---|---|---|---|
| pH | toezichthouder, pH-meter PH-12 | afvalwater in het controleputje van LP1 | 8,2 |
| temperatuur | toezichthouder, sonde van PH-12 | idem | 21,4 °C |
| debiet (24 uur) | debietmeter DM-LP1 van de exploitant, afgelezen door de toezichthouder | lozing LP1 | 34,8 m³ |
| staal S-2026-0311-01 | toezichthouder (staalname), Labo Fictief (analyse) | afvalwater LP1 | Ni 1,84 mg/L; Zn 1,12 mg/L |
| tegenstaal S-2026-0311-01T | toezichthouder (staalname), labo van de exploitant (analyse) | idem | Ni 1,79 mg/L |
| foto's | toezichthouder, camera CAM-07 | AWZI1, bypassleiding | 6 opnames, 09:32–09:41 |
| verklaring | vertegenwoordiger van de exploitant | — | defect sinds eind december 2025 |
| kopie van het meetregister | toezichthouder | — | drie ontbrekende maanden |

### 7.3 Afgeleide gegevens

| Wat | Afgeleid uit | Resultaat |
|---|---|---|
| geschatte dagvracht nikkel | debiet en concentratie nikkel | 64 g/dag |
| overschrijdingsfactor | concentratie nikkel en grenswaarde | 3,7 × de grenswaarde |
| kwalificatie per vaststelling | vaststelling en milieuvoorschrift | naleving, schending, vermoedelijk misdrijf |

### 7.4 Output

| Document of beslissing | Opgesteld door | Bestemmeling | Rechtsgrond |
|---|---|---|---|
| bewijs van staalname | toezichthouder | exploitant | KVH art. 15, §1, tweede lid |
| raadgeving, waarschuwing | toezichthouder | exploitant | KVH art. 10; art. 4, §1, 1° |
| bestuurlijke beveiligingsbeslissing (beveiligingsbevel) | toezichthouder | exploitant | KVH art. 65, 67 |
| bekrachtigingsbeslissing | herstelinstantie | exploitant | KVH art. 67, §2 |
| proces-verbaal | toezichthouder | openbaar ministerie; afschrift aan beboetingsinstantie en herstelinstantie | KVH art. 9, §2, §5 |
| controleverslag (opvolgende controle) | toezichthouder | dossier | KVH art. 9, §2, vierde lid |
| attest van uitvoering | toezichthouder | exploitant | KVH art. 72 |
| beslissing tot bestuurlijke vervolging, kennisgeving | beboetingsinstantie | exploitant | KVH art. 38, 40 |
| sanctiebeslissing | beboetingsinstantie | exploitant | KVH art. 41 |

### 7.5 Vastgelegde informatie (registers en dossier)

| Waar | Wat | Rechtsgrond |
|---|---|---|
| digitaal klassement | waarschuwing, proces-verbaal, controleverslag, beslissingen van de beboetingsinstantie (elektronisch, gekwalificeerd ondertekend) | KVH art. 4, §1 |
| maatregelenregister | de beveiligingsbeslissing en de bekrachtiging; beschrijving in tijd, ruimte en materialiteit; identificatie van de exploitant | KVH art. 81, 82 |
| bestuurlijk sanctieregister | de beslissing tot vervolging en de sanctiebeslissing; feiten in tijd, ruimte en materialiteit; ondernemingsnummer | KVH art. 77, 78 |
| inspectiedossier | aanleiding, controles, vaststellingen, stukken, opvolging | domeinmodel |

---

## 8. Domeinvragen die het datavoorbeeld moet beantwoorden

1. Welke controle vond plaats, wanneer (begin en einde), door welke toezichthouder, bij welke
   exploitant en op welke exploitatie, en met welke aanleiding?
2. Welk emissiepunt werd gecontroleerd, en welke installatie loost erop?
3. Welke stof emitteert het bedrijf via dat punt, in welke concentratie en met welke geschatte
   vracht?
4. Welke grenswaarde geldt, uit welke vergunning en welke voorwaarde?
5. Wie nam het staal, wanneer en waar? Welk labo analyseerde het, met welke methode, en wat
   zijn de resultaten van staal en tegenstaal?
6. Welke metingen deed de toezichthouder zelf ter plaatse, met welk toestel?
7. Wat heeft de exploitant gerapporteerd (jaarvracht, zelfcontroles), en wat ontbreekt?
8. Welke vaststellingen volgen uit de vergelijking van meetwaarde en grenswaarde, en hoe zijn ze
   gekwalificeerd (naleving, inbreuk, misdrijf)?
9. Op welke bewijsstukken (staal, foto's, verklaring, kopie) steunt elke vaststelling?
10. Welke handhavingsinstrumenten volgden (raadgeving, waarschuwing, beveiligingsbevel,
    proces-verbaal), door wie, wanneer, op welke rechtsgrond, en met welke termijnen?
11. Is de opgelegde maatregel uitgevoerd, en hoe is dat vastgesteld (melding, opvolgende controle,
    attest)?
12. Welke beslissing nam de beboetingsinstantie, en welke sanctie werd opgelegd?

---

## 9. Lezing voor het model (hint, geen modelkeuze)

Voor de mapping met de skill `new-example`, te toetsen aan de gids:

- de **controle** als activiteit (`prov:Activity`) met de stappen T1–T10, en het **inspectietype**
  als plan of procedure (P-PLAN);
- de **staalname** als `sosa:Sampling` met het staal als resultaat (`sosa:Sample`,
  `sosa:isSampleOf` de lozing);
- de **analyses** en de **metingen ter plaatse** als `sosa:Observation`s met een resultaat in
  QUDT en een eenheid uit CSOR (R3), en het tegenstaal als tweede staal van hetzelfde water;
- de **lozing** als feature of interest volgens het patroon *Emission as feature of interest*
  (`patterns.md`), gegenereerd door de activiteit van de exploitant, op emissiepunt LP1 (RIEPR);
- de **dagvracht** als afgeleide observatie (R7, R13);
- de **vaststelling** als vergelijking van een resultaat met een milieuvoorschrift: welke klasse
  en welke relatie, is een open punt voor het beslisdocument;
- de **documenten en beslissingen** (proces-verbaal, bevel, sanctiebeslissing) als stukken in een
  zaak (OSLO Dossier), met de rechtsgrond als ELI.

---

## 10. Aannames en open vragen

1. **Integraal milieujaarverslag en zelfcontrole** komen uit VLAREM en de vergunning, niet uit het
   KVH of titel XVI van het DABM. Welke rapportering raadpleegt de toezichthouder in de praktijk?
2. **Kwalificatie van vaststelling 2:** staat het niet uitvoeren van zelfcontroles op de
   inbreukenlijst van de Vlaamse Regering (DABM art. 16.6.6, §1)? Zo niet, dan is het een misdrijf
   (DABM art. 16.6.1).
3. **Tegenstaal:** het KVH laat de regels over het tegenstaal aan de Vlaamse Regering (art. 15,
   §3). Welke regels gelden voor afvalwater (VLAREL, VLAREM)?
4. **Steekmonster of mengmonster:** geldt de grenswaarde in de vergunning voor een steekmonster?
5. **Beveiligingsbevel of herstelbeslissing:** zou de inspectiedienst hier een beveiligingsbevel
   geven (KVH art. 63) of eerst de herstelinstantie laten aanmanen (KVH art. 49)?
6. **Controleverslag of proces-verbaal** bij de opvolgende controle: volstaat een controleverslag
   als er geen nieuwe schending is (KVH art. 9, §2, vierde lid)?
7. **Proces-verbaal en verslag van vaststelling:** welk document gebruikt de inspectiedienst voor
   een emissie, en wanneer gaat er een afschrift naar de herstelinstantie (KVH art. 9, §5)?
8. **Bedragen** (dwangsom, geldboete) zijn fictief; gelden er richtlijnen of beleidslijnen voor de
   bepaling ervan (KVH art. 31, art. 76)?
