# UC38 — Herstelschikking aangaan en uitvoering opvolgen

Voorstel voor een eigen use case voor tabblad 5 (herstelschikking) van
`Use flow handhavingstraject PV tot afsluiten_To Be.drawio` (KVH art. 48, 60–62; OHB art. 12). In de
inspectie-repo is de herstelschikking nu enkel een **soort** beslissing in UC18; dat volstaat niet
voor de gesprekken, de bekrachtiging, de authentieke akte en vooral de **modaliteiten van
uitvoering**. Status: **voorstel**, nog niet opgenomen in `inspectie/analyse/use-cases.md` en
`releaseplan.yml`.

| | |
|---|---|
| Context | kantoor |
| Primaire actor | toezichthouder als herstelinstantie (TH1) |
| Andere actoren | overtreder en andere belanghebbenden (partijen bij de schikking), HHM (nalezen), wie bekrachtigt (zie tabel), instrumenterend ambtenaar (authentieke akte), entiteit die premies of subsidies uitbetaalt (goedkeuring, optioneel) |
| Trigger | een overtreder of belanghebbende vraagt een herstelschikking, of de herstelinstantie neemt zelf het initiatief (V12) |

Begin: **T23 publieke schade vastgesteld** (ook tijdens een aanmaning of herstelprocedure). Eind: een
**uitvoerbare herstelschikking** met actiepunten per fase, waarvan de uitvoering gecontroleerd wordt
(UC25, UC36).

## Doel

Met de overtreder (en eventueel andere belanghebbenden) afspraken maken over **vrijwillig herstel**
van de publieke schade, die afspraken rechtsgevolg geven (bekrachtiging en authentieke akte), en de
uitvoering ervan per fase laten **controleren**, tot een attest van uitvoering of een vervolg bij
miskenning.

## Hoofdscenario

### Deel A — Afspraken maken

1. De toezichthouder registreert de **vraag** of zijn eigen initiatief bij de publieke schade. Het
   systeem neemt de feiten, de belanghebbenden en een eventuele lopende aanmaning of
   herstelprocedure over.
2. Hij beoordeelt of een herstelschikking **opportuun en mogelijk** is. Het systeem toont de
   voorwaarden van art. 60 als geheugensteun, niet als verplichte checklist: herstel volgens
   art. 48, de partijen hebben de nodige rechten, geen afbreuk aan een rechterlijke beslissing.
3. Hij registreert de **gesprekken** (datum, deelnemers, korte neerslag of stuk). Het aantal is vrij.
4. Hij stelt de **herstelschikking** op. Het systeem vult voor wat al bekend is; hij legt de
   **modaliteiten van uitvoering** vast (zie hieronder).
5. Het systeem genereert de herstelschikking. De **partijen ondertekenen**; de toezichthouder
   registreert per partij de datum van ondertekening (en laadt het ondertekende stuk op als het op
   papier gebeurde).

### Deel B — Rechtsgevolg geven

6. Het systeem stelt voor wie **bekrachtigt** (OHB art. 12), op basis van het domein en het bedrag:

   | Domein en herstelinstantie | Bekrachtigt |
   |---|---|
   | RO | Vlaamse herstelraad |
   | milieu, Vlaamse herstelinstantie | leidend ambtenaar; minister als het onherstelde deel meer dan 500.000 euro waard is |
   | milieu, lokale herstelinstantie | college van burgemeester en schepenen |

   Voorziet de schikking in voordelen met premies of subsidies (art. 61, 3° en 4°), dan vraagt het
   systeem ook de goedkeuring van de entiteit die ze uitbetaalt (art. 62, §1).
7. De toezichthouder registreert de **bekrachtiging** (datum, stuk). Het systeem maakt een taak om de
   **authentieke akte** te laten opmaken door de instrumenterend ambtenaar (art. 62, §1, 2°) en
   registreert daarna de datum en het stuk van de akte. Pas dan heeft de schikking rechtsgevolg.
8. Het systeem registreert de herstelschikking in het VHP (UC18, soort *herstelschikking*; UC22) en
   neemt ze op in het maatregelenregister, of laat ze binnen 60 dagen overschrijven bij impact op een
   onroerend goed (art. 82, 4°, f; art. 85).

### Deel C — Uitvoering opvolgen

9. Het systeem zet per fase de **actiepunten** met hun herstel- of betalingstermijn klaar en bewaakt
   ze (UC24). Per fase en per verantwoordelijke partij komt een taak *uitvoering controleren* op de
   einddatum.
10. Meldt een partij de uitvoering van een fase (UC25), dan **beoordeelt** de toezichthouder ze
    (UC36): uitgevoerd, of niet (volledig) uitgevoerd. Een fase die uitgevoerd is, sluit; de
    volgende fase loopt.
11. Is de **laatste fase** uitgevoerd, dan maakt het systeem het **attest van uitvoering** (UC36) en
    is het spoor herstel van de betrokken feiten gesloten.

## Modaliteiten van uitvoering

Wat de toezichthouder in stap 4 vastlegt. Het systeem stelt telkens een standaard voor.

| Modaliteit | Inhoud | Regel |
|---|---|---|
| **Herstel** | feitelijk herstel (ook een **gelijkwaardige toestand**, aangepast aan het project van de partijen), financieel equivalent, of een combinatie | art. 48; art. 61, 1° |
| **Fasering** | herstel- en betalingstermijnen, gefaseerd als dat nodig is; per fase de actiepunten en de einddatum | art. 60, 4° |
| **Wie voert uit** | standaard hoofdelijk door alle partijen; of een **verdeling** van de herstelplicht per partij, of vrijstelling van een partij | art. 60, 1°; art. 61, 6°; art. 62, §3 |
| **Financieel equivalent** | het bedrag, met een **korting** van maximaal 50%; betalingstermijn en betaalwijze | art. 61, 2° |
| **Premies en subsidies** | deels niet terugvorderen of toch deels toekennen, telkens maximaal 50% | art. 61, 3° en 4° |
| **Zekerheid** | een andere zekerheidsstelling dan de wettelijke hypotheek | art. 61, 5° |
| **Dwangsom bij miskenning** | verplicht: bedrag ineens, per tijdseenheid of per overtreding; voor het geheel of per maatregel; **niet** op betalingen | art. 60, 5° |
| **Bestuursdwang bij miskenning** | standaard ja; nee alleen als het niet mogelijk of niet zinvol is gelet op de schade (met een korte reden) | art. 60, 6° |
| **Melding van uitvoering** | per fase: wat de partij moet melden en met welke bewijzen | art. 72 |
| **Kosten** | de kosten van opmaak, registratie en overschrijving van de akte zijn voor de partijen | art. 62, §3 |

De voordelen (korting, premies, zekerheid, verdeling) gelden alleen voor wie tot de schikking
toetrad (art. 61, laatste lid). Het systeem toont dat bij elke partij.

## Alternatieve en uitzonderingsscenario's

- **2a. Geen herstelschikking**: de toezichthouder vindt ze niet opportuun of de gesprekken leveren
  niets op. Hij registreert dat kort; het herstel volgt een ander spoor (aanmaning, UC18-B
  herstelprocedure, gerechtelijk herstel).
- **5a. Een partij tekent niet**: de schikking geldt alleen voor wie tekent. Het systeem past de
  partijen aan; de toezichthouder beslist of de schikking zonder die partij zinvol blijft.
- **7a. Bekrachtiging geweigerd**: de schikking heeft geen rechtsgevolg. De toezichthouder past ze
  aan (terug naar stap 4) of kiest een ander spoor.
- **10a. Fase niet (volledig) uitgevoerd** (miskenning van de afspraken): de toezichthouder deelt het
  resultaat mee (UC36) en kiest zelf het vervolg:
  - de verbeurde **dwangsom** invorderen (UC35);
  - **bestuursdwang** toepassen, als de schikking dat voorziet;
  - een **verlenging** bij schriftelijke overeenkomst (UC26, *overeenkomst verlenging termijn*);
  - een ander herstelspoor (UC18-B, gerechtelijk herstel).
- **10b. Termijn verstreken zonder melding**: het systeem signaleert het (UC24); de toezichthouder
  controleert of kiest een vervolg zoals in 10a. Er gebeurt niets automatisch.
- **Betaling van het financieel equivalent uitgebleven**: geen dwangsom; de bekrachtigde schikking of
  de akte is de titel voor de invordering (UC26).
- **Lopende aanmaning of herstelprocedure**: het systeem toont ze; de toezichthouder beslist of hij
  een lopende procedure stopzet.

## Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| **T14 bestuursdocument opgemaakt** (soort *herstelschikking*) | UC20 nalezen, daarna ondertekening door de partijen, bekrachtiging en akte (deel B) |
| herstelschikking uitvoerbaar, actiepunten per fase lopen | UC24, UC25, UC36 |
| laatste fase uitgevoerd: attest van uitvoering | UC36, UC26, UC28 |
| miskenning | UC35, UC26 of UC18-B |
| geen herstelschikking | ander herstelspoor (UC18) |

## Gegevens

Vraag of initiatief (datum, van wie), gesprekken (datum, deelnemers, neerslag), herstelschikking
(datum, partijen, publieke schade), modaliteiten (herstel, fasen met actiepunten en termijnen,
verdeling van de herstelplicht, financieel equivalent en korting, premies en subsidies,
zekerheidsstelling, dwangsom, bestuursdwang en reden als die ontbreekt, melding van uitvoering),
ondertekening per partij, bekrachtiging (instantie, datum, stuk), goedkeuring premies, authentieke
akte (datum, stuk), registratie in het maatregelenregister of overschrijving, status per fase.

## Regelgeving

KVH art. 48 (feitelijk herstel en financieel equivalent), art. 60 (voorwaarden: fasering, dwangsom, bestuursdwang), art. 61 (voordelen), art. 62
(bekrachtiging, authentieke akte, kosten, hoofdelijkheid), art. 72 (melding en controle), art. 82,
4°, f en art. 85 (maatregelenregister, overschrijving); OHB art. 12 (wie bekrachtigt).

## VHP

`PostPubliekeSchadeBeslissingDtoV2` met soort *herstelschikking* (UC18): verplicht `bestuursdwang`,
`dwangsom.aanwezig`, `maatregelenAanwezig`; bij kosten, waarborg of bedrag het bedrag en de valuta.
Vervolgstappen voor attest, verlenging en miskenning via UC26.

## Aanpassingen aan bestaande use cases

| Use case | Aanpassing |
|---|---|
| UC18 | Voor de soort *herstelschikking* verwijzen naar UC38. |
| UC24 | Termijnen per fase bewaken; signaal bij een ontbrekende bekrachtiging of akte. |
| UC36 | Beoordeling per fase; het attest pas na de laatste fase. |
| UC81 | Sjabloon voor de herstelschikking. |
| releaseplan | UC38 toevoegen. |

## Open punten

Deze punten horen in `inspectie/analyse/beslisdocument.md`:

1. Wie is voor onze dienst het "personeelslid dat de Vlaamse Regering aanwijst" voor de
   bekrachtiging in milieu (art. 62, §1; OHB art. 12)?
2. Wie is de instrumenterend ambtenaar voor de authentieke akte, en hoe komt de akte terug in DBS?
3. Moet de herstelschikking ook door de HHM nagelezen worden vóór ze naar de partijen gaat?
4. Wordt een herstelschikking die niet tot stand komt (2a, 5a, 7a) in het VHP geregistreerd, of
   alleen in DBS?
