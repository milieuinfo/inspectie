---
begin: [T10, T19, T22, T24]
eind: [T21, T25]
---

# UC24 — Termijnen bewaken

| | |
|---|---|
| Context | systeem |
| Primaire actor | DBS (de applicatie) |
| Andere actoren | toezichthouder (ontvangt de opvolgtaak) |
| Trigger | dagelijks; of een gebeurtenis die een termijn doet beginnen of eindigen |

Overzicht van de keten: [`analyse/use-cases.md`](../../../../analyse/use-cases.md).

## Doel

De schakel tussen "de termijn loopt" en de volgende stap: bij het verstrijken van een termijn, of bij een
melding van uitvoering, een **opvolgtaak** maken zodat de opvolging niet vergeten wordt.

## Begintoestand

- **T19 kennisgeving geslaagd**: een actiepunt met een uitvoeringstermijn als duur;
- **T10 wacht op analyseresultaten**: opvolgtaak "analyseverslag over X dagen" (UC04);
- **T22 uitvoering gemeld** (UC25);
- een verplicht verslag na een bezoek aan een GPBV-installatie: binnen 60 dagen aan de exploitant,
  binnen 4 maanden openbaar (UC12, UC13; Omgevingshandhavingsbesluit, bijlage 5, art. 7);
- **T24 vervolgstap geregistreerd**: een termijn verlengd in een schriftelijke overeenkomst (UC26);
- een gevraagde informatie met termijn (UC06), een herstelprocedure (beslissing binnen 180 dagen, art. 54);
- een handhavingsverzoek (UC01, 1a; UC32): de beslissing bereikt de verzoeker uiterlijk 60 dagen na de
  kennisgeving van het verzoek (Omgevingshandhavingsbesluit, art. 13, §3), tenzij het verzoek naar een
  andere herstelinstantie gaat (UC32, 2a en 7a; beslisdocument, A6 en A14); een verzoek tot regularisatie van een handhavingsverzoek:
  de verzoeker regulariseert binnen 7 dagen na de kennisgeving (Omgevingshandhavingsbesluit, art. 13, §2;
  UC32, 3a);
- een vastgesteld feit met het kenmerk *ernstige schending* (UC09): een bijkomend bezoek ter plaatse
  binnen zes maanden (Omgevingshandhavingsbesluit, bijlage 5, art. 4; Seveso-samenwerkingsakkoord,
  art. 33, §8; beslisdocument A11);
- een controle van een Seveso-inrichting: de conclusies en de noodzakelijke corrigerende acties binnen
  vier maanden aan de exploitant (Seveso-samenwerkingsakkoord, art. 33, §7);
- een beveiligingsbeslissing van een toezichthouder die een herstelinstantie moet bekrachtigen (binnen
  veertien dagen, art. 67, §2), een ontvangen of eigen overdracht (UC29), een bekrachtigingsbeslissing
  (afschrift aan de adressanten binnen twee werkdagen). Bij een bekrachtiging binnen de dienst (UC18,
  stap 6): op dag 10 een signaal aan de toegewezen persoon en de beslisser, met de HHM in kopie; na
  dag 14 *mogelijk vervallen*, zonder automatische status (beslisdocument, A14);
- een mondelinge beveiligingsbeslissing (UC18): binnen vijf werkdagen schriftelijk bevestigd (art. 67,
  §1); de termijnen erin lopen vanaf het moment dat ze werd uitgesproken (art. 70, §3, tweede lid).

## Hoofdscenario

1. Na een geslaagde kennisgeving bepaalt het systeem per ontvanger de **datum van kennisgeving**. Het
   uitgangspunt: een termijn begint nooit te vroeg.

   | Verzending | Datum van kennisgeving | Gegeven uit het VHP |
   |---|---|---|
   | aangetekend op papier | de derde werkdag na de afgifte aan bpost (art. 7) | `paperStatus.tijdstipAfgeleverd` |
   | aangetekend met ontvangstbevestiging op papier | de latere van de datum op het ontvangstbewijs en de derde werkdag na de afgifte | `datumOntvangstbevestiging` (UC23, stap 7), `tijdstipAfgeleverd` |
   | aangetekend, niet afgehaald of teruggestuurd | de derde werkdag na de afgifte: het vermoeden van art. 7 blijft gelden | `tijdstipAfgeleverd`, bpost-status |
   | via eBox (aangetekend of niet) | de derde werkdag na de verzending, tot het VHP antwoordt (beslisdocument C11) | `tijdstipKennisgevingVerstuurd` |
   | niet aangetekend op papier | de derde werkdag na de verzending; een vervaltermijn kan zo niet beginnen (art. 7) | `tijdstipKennisgevingVerstuurd` |
   | mondelinge beveiligingsbeslissing | het moment van uitspreken (art. 70, §3) | registratie in UC18 |

   Werkdagen telt het systeem met een kalender van werkdagen (releaseplan, V25; beslisdocument B17).
   Daarna berekent het per actiepunt de **einddatum**: de termijn loopt vanaf de dag na de datum van
   kennisgeving, in kalenderdagen (art. 7). Bij een **uitvoerbaar gewaarmerkte beslissing** is de
   kennisgeving de betekening: de termijnen en de dwangsom lopen vanaf de dag erna, tenzij de beslissing
   iets anders bepaalt (art. 70, §3 en §4). Het systeem vult de `einddatum` in het VHP aan waar die
   bestaat (UC18, UC19).
2. Het systeem bewaakt dagelijks alle lopende termijnen.
3. Een termijn nadert: het systeem toont hem in de werkvoorraad (UC94).
4. Een termijn verstrijkt **zonder** melding van uitvoering: het systeem maakt een **opvolgtaak** voor de
   toezichthouder, met een voorstel voor de volgende stap:

   | Herkomst van het actiepunt | Voorstel |
   |---|---|
   | waarschuwing | opvolgcontrole (UC02); is de termijn genegeerd, een aanvankelijk pv of verslag van vaststelling in hetzelfde dossier (UC16); tijdig in regel: spoor sanctie gesloten |
   | aanmaning, herstelschikking | opvolgcontrole (UC02); daarna herstelprocedure (UC18) |
   | beveiligings- of herstelbeslissing | opvolgcontrole (UC02); de uitvoerbaar gewaarmerkte titel bezorgen aan de gerechtsdeurwaarder, ook voor de inning van een verbeurde dwangsom (UC26); ambtshalve uitvoering (art. 71) |
   | raadgeving, controleverslag, intern | opvolgcontrole (UC02) |
   | ernstige schending (UC09) | opvolgcontrole binnen zes maanden (UC02) |

5. Bij een **melding van uitvoering** (T22): een opvolgtaak om de uitvoering te controleren (UC02, of
   meteen een administratieve controle starten, UC05).
6. Het systeem bewaakt per vastgesteld feit het verval van de mogelijkheid tot een bestuurlijke sanctie
   (Kaderdecreet, art. 35) en de verjaring van het herstel (art. 50). Verstrijkt een van beide, dan is
   het betrokken spoor gesloten; zijn beide sporen gesloten, dan is het feit afgehandeld (T25;
   beslisdocument, A3 en A11).
7. Na de kennisgeving van een beslissing toont het systeem tot wanneer **beroep** mogelijk is (45 dagen,
   art. 102/2; tegen een bestuurlijke herstelbeslissing 20 dagen bij de Vlaamse minister,
   Omgevingshandhavingsbesluit, art. 14), ter informatie: er volgt geen taak.

## Alternatieve en uitzonderingsscenario's

- **Ingelezen dossier** (UC31): geen opvolgtaken voor termijnen die buiten DBS gestart werden;
  alleen voor een stap die in DBS gezet werd (afspraak 11/12/2026).
- **Termijn verlengd** in een schriftelijke overeenkomst: de einddatum schuift mee; vervolgstap
  *overeenkomst verlenging termijn* (UC26).
- **Kennisgeving aan een van de ontvangers mislukt**: voor die ontvanger loopt er geen termijn.
- **Eigen uiterste datums in werkdagen** (de bevestiging binnen vijf werkdagen, het afschrift van de
  bekrachtiging binnen twee werkdagen): het systeem rekent ze zo dat we ze nooit missen (B17).

## Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| **T21 termijn verstreken** (met opvolgtaak) | UC02 controle plannen, UC16 pv opmaken, UC18 beslissing over publieke schade |
| opvolgtaak na **T22** | UC02 / UC05 (administratieve controle) |
| **T25 feit afgehandeld** (verval of verjaring) | UC28 handhavingsdossier afsluiten |

## Gegevens

Termijnen (datum van kennisgeving en hoe ze bepaald is, aanvang, duur, einddatum per ontvanger),
opvolgtaken, kalender van werkdagen.

## Regelgeving

Kaderdecreet, art. 7 (berekening van termijnen; aangetekende brief ontvangen op de derde werkdag na de
afgifte), art. 10, §2 (waarschuwing), art. 49 (aanmaning), art. 54 (beslissing binnen 180 dagen),
art. 67, §1 (bevestiging binnen vijf werkdagen) en §2 (bekrachtiging binnen veertien dagen, afschrift
binnen twee werkdagen), art. 70, §3 en §4 (termijnen en dwangsom van een uitvoerbaar gewaarmerkte
beslissing lopen vanaf de dag na de betekening; bij een mondelinge beslissing vanaf het uitspreken),
art. 72 (melding van uitvoering), art. 102/2 (beroep binnen 45 dagen).
Omgevingshandhavingsbesluit, art. 13, §2 (regularisatie van een handhavingsverzoek binnen 7 dagen) en §3
(beslissing op een handhavingsverzoek binnen zestig dagen),
art. 14 (beroep tegen een bestuurlijke herstelbeslissing binnen twintig dagen), bijlage 5, art. 4
(bijkomend bezoek binnen zes maanden na een ernstige schending) en art. 7 (verslag). Seveso-
samenwerkingsakkoord, art. 33, §7 (conclusies binnen vier maanden) en §8 (aanvullende controle binnen
zes maanden). Een wettelijke termijn is in de applicatie een regel met een startgebeurtenis, een duur
en een rechtsgrond (beslisdocument A11).

## VHP

`einddatum` van een beslissing (optioneel) waar die pas na de kennisgeving bekend is. De datums van een
kennisgeving komen uit `GetKennisgevingDto` (UC23); voor de eBox geeft het VHP alleen *gelezen* zonder
tijdstip (beslisdocument C11).

## Bron

Afspraak 9/12/2026 (opvolging van dossiers en taken). Userflow *voorbereiding*: "opvolging
analyseverslag monsternamenummer over X dagen". Datum van kennisgeving en betekening: toets van
14/12/2026.

## Open vragen

In het [beslisdocument](../../../../analyse/beslisdocument.md): A3, A11, B12, B15 (de
*herinnering* als mogelijke volgende stap), B17, C11.
