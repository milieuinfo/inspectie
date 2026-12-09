# Regelgevend kader

Stand van de regelgeving: Codex en Justel, opgehaald tussen 30/11/2026 en 08/12/2026. De
opgehaalde teksten staan in [Regelgeving](https://milieuinfo.github.io/inspectie/analyse/regelgeving/) op de site van het project.

## Inleiding

Deze pagina geeft een overzicht van de regelgeving die het werk van de inspectie binnen het
beleidsdomein Omgeving bepaalt: welke regels de inspectie handhaaft, volgens welke procedures, en
welke regels de verwerking van de gegevens in de nieuwe applicatie bepalen. Per tekst staat waarom
hij relevant is voor de applicatie.

Sinds **1 april 2026** verloopt de omgevingshandhaving volgens het **Kaderdecreet Vlaamse
Handhaving** (KVH). Het KVH regelt toezicht, sanctionering, herstel en beveiliging voor alle
regelgeving die het van toepassing verklaart. De materiële regelgeving (DABM, VCRO, VLAREM, …)
bepaalt nog *welke* verplichtingen er zijn en *wie* bevoegd is. Wat vroeger in titel XVI van het
DABM en titel VI van de VCRO stond, is grotendeels opgeheven. De pagina [*Regelgevend kader* van BA
Omgevingshandhaving](https://confluence.omgeving.vlaanderen.be/confluence/pages/viewpage.action?pageId=212457289) (BAOHH, juni 2024) beschrijft nog de toestand van vóór die datum.

## 1. Handhavingsregelgeving

### Kaderdecreet Vlaamse Handhaving (KVH)

Kaderdecreet van 14 juli 2023 over de handhaving van Vlaamse regelgeving.
[Codex](https://codex.vlaanderen.be/portals/codex/documenten/1038742.html) ·
[ELI](https://www.ejustice.just.fgov.be/eli/decreet/2023/07/14/2023044829/justel)

Het KVH is het procedurele kader van de applicatie. Het definieert de meeste handhavingsbegrippen
(art. 2), en de [thesaurus](https://milieuinfo.github.io/inspectie/begrippen/) neemt die letterlijk over.

| Hoofdstuk | Inhoud | Relevantie voor de applicatie |
|---|---|---|
| 1. Algemene bepalingen en definities | definities (art. 2); toepassingsgebied (art. 3); elektronische bestuursdocumenten en digitaal klassement (art. 4); geheim van het bestuurlijk opsporingsonderzoek en beperking van de rechten uit de AVG (art. 5); bewaartermijnen (art. 6); kennisgeving en termijnen (art. 7) | begrippen; elektronische opmaak en ondertekening; bewaring; kennisgeving |
| 2. Toezicht en opsporing | de toezichthouder (art. 8); raadgevingen en waarschuwingen (art. 10); controleverslag, verslag van vaststelling, proces-verbaal en administratief verslag (art. 9); bevoegdheden (onderzoek, betreding, …) | kernproces van de inspectie: controle, vaststelling, bestuursdocumenten |
| 3. Bestuurlijke sanctionering | beboetingsinstantie, vervolgingsbeslissingen, gewone en vereenvoudigde sanctieprocedure | doorgifte aan de beboetingsinstantie; het sanctiedossier is VHP-domein |
| 4. Herstel | herstelinstantie, bestuurlijk herstelbevel en bestuursdwang (art. 52), gerechtelijke herstelprocedure, herstelschikking | hersteldossier, publieke herstelmaatregelen |
| 5. Beveiliging | bestuurlijke beveiligingsbeslissing en -maatregelen | beveiligingsmaatregelen bij een vaststelling |
| 6. Uitvoering en toebedeling van handhavingsopbrengsten | uitvoering van sancties en maatregelen | opvolging van de uitvoering |
| 7. Rechtsbescherming van derden | | |
| 8. Algemene beleidslijnen | beleidslijnen (art. 76) | basis voor de beleidslijnen in het Omgevingshandhavingsbesluit |
| 9. Registers en publiciteit | bestuurlijk sanctieregister (art. 77–80), maatregelenregister (art. 81–83), arrestendatabank (art. 84), publiciteit | gegevens die het VHP bijhoudt en die de applicatie doorgeeft |
| 10. Aanvullende bepalingen | o.a. handhavingsverzoek, stakingsbevel bij verhindering van toezicht (art. 102), beroep bij het Handhavingscollege | |
| 11–12. Straffen en slotbepalingen | overgangsrecht (art. 105–107); opheffing van het kaderdecreet bestuurlijke handhaving van 22 maart 2019 (art. 108) | oude dossiers, zie §3 |

Bepalingen met een rechtstreeks gevolg voor de applicatie:

- **Toepassingsgebied (art. 3).** Het KVH geldt voor regelgeving die het bij decreet van toepassing
  verklaart. Art. 4, 6 en 77 tot 83 (digitalisering en registers) gelden voor regelgeving die de
  Vlaamse Regering aanwijst; voor het DABM en de VCRO doet ze dat in het Aansluitersbesluit (zie
  verder).
- **Elektronische bestuursdocumenten (art. 4).** Raadgevingen, waarschuwingen,
  processen-verbaal, verslagen van vaststelling, controleverslagen en administratieve verslagen
  worden uitsluitend elektronisch opgemaakt, met een gekwalificeerde elektronische handtekening
  (eIDAS). Ze worden bewaard in het digitaal klassement van de entiteit bevoegd voor Justitie en
  Handhaving, en via een beveiligd portaal ter beschikking gesteld en ter kennis gebracht. Voor
  milieu en ruimtelijke ordening maakt het Aansluitersbesluit een uitzondering voor raadgevingen,
  waarschuwingen en controleverslagen.
- **Geheim en gegevensbescherming (art. 5).** Het bestuurlijk opsporingsonderzoek is geheim tot
  de beslissing van de beboetingsinstantie. Tijdens een controle of onderzoek kunnen de rechten uit
  art. 12 tot 22 van de AVG worden beperkt, onder voorwaarden.
- **Bewaartermijnen (art. 6).** Die worden vastgelegd in beheersregels volgens het Bestuursdecreet
  (art. III.81) en daarna door de Vlaamse Regering.
- **Kennisgeving (art. 7).** Een kennisgeving die een vervaltermijn doet lopen, gebeurt met een
  beveiligde zending. Een aangetekende brief wordt geacht ontvangen te zijn op de derde werkdag na de
  afgifte bij de post.
- **Overgang (art. 105–107).** Procedures die vóór de toepassing van het KVH formeel waren
  opgestart, worden afgehandeld volgens de oude regels. Oude beslissingen behouden hun rechtskracht.
  Wie vroeger een proces-verbaal of verslag van vaststelling mocht opmaken, is gedurende maximaal
  vijf jaar van rechtswege toezichthouder.

### Implementatiedecreet

Decreet van 26 april 2024 tot wijziging van diverse decreten, wat betreft de implementatie van het
Kaderdecreet Vlaamse Handhaving van 14 juli 2023.
[ELI](https://www.ejustice.just.fgov.be/eli/decreet/2024/04/26/2024005643/justel)

Verklaart het KVH van toepassing op onder meer het DABM (art. 16.1.1, §2) en de VCRO
(art. 6.1.2), en heft de eigen handhavingsprocedures in die decreten op. Voor het domein Omgeving
in werking sinds 1 april 2026 (Omgevingshandhavingsbesluit, art. 25).

### Aansluitersbesluit

Besluit van de Vlaamse Regering van 17 november 2023 over de digitalisering van de handhaving van
diverse Vlaamse regelgeving, gewijzigd bij besluit van 26 september 2025.
[ELI](https://www.ejustice.just.fgov.be/eli/besluit/2023/11/17/2023047629/justel)

Wijst de regelgeving aan waarop de digitaliseringsbepalingen en registers van het KVH van toepassing
zijn: de wettelijke basis van het Vlaams Handhavingsplatform (VHP). Sinds 1 april 2026 geldt voor
titel XVI van het DABM en titel VI van de VCRO (en o.a. onroerend erfgoed, varend erfgoed en
wonen):

- **KVH, art. 4, 6 en 80** (elektronische opmaak en digitaal klassement, bewaartermijnen, gebruik
  van de informatie) (art. 1). Art. 4 geldt ook voor lokale overheden. De verplichting tot
  elektronische opmaak geldt **niet** voor schriftelijke raadgevingen en waarschuwingen
  (KVH, art. 4, §1, 1°) en controleverslagen. Ze geldt wel voor processen-verbaal, verslagen van
  vaststelling, administratieve verslagen en de beslissingen van beboetings- en herstelinstanties.
- **KVH, art. 77 tot 79** (bestuurlijk sanctieregister) (art. 2).
- **KVH, art. 81 tot 83** (maatregelenregister) (art. 3).
- **Toegang tot het digitaal klassement** (art. 8): processen-verbaal en verslagen van vaststelling
  zijn toegankelijk voor de politie en voor de inspectiediensten die toezichthouders voor dezelfde
  regelgeving tewerkstellen; de bestuursdocumenten van art. 4, §1, 2° tot 4°, voor de
  beboetingsinstanties; processen-verbaal en verslagen van vaststelling voor de herstelinstanties.

Justel toont deze versie nog als *toekomstig recht*, met als datum van inwerkingtreding
1 april 2026 (tekstbijwerking tot 19/06/2026).

### Omgevingshandhavingsbesluit

Besluit van de Vlaamse Regering van 23 mei 2025 over de omgevingshandhaving.
[Codex](https://codex.vlaanderen.be/portals/codex/documenten/1041019.html) ·
[ELI](https://www.ejustice.just.fgov.be/eli/besluit/2025/05/23/2025004140/justel)

Uitvoeringsbesluit van het KVH voor milieu en ruimtelijke ordening, in werking sinds 1 april 2026.

| Onderdeel | Inhoud | Relevantie voor de applicatie |
|---|---|---|
| Hoofdstuk 2 | aanstelling van toezichthouders (art. 6): welke entiteiten, en hun bevoegdheidspakketten (VCRO, milieubeheerregelgeving, milieuhygiëneregelgeving, geluid); beperking voor inrichtingen van klasse 1 (art. 6, §4); opleiding; technische controles | rollen en bevoegdheden van gebruikers |
| Hoofdstuk 4 | herstelinstanties, herstelschikkingen, handhavingsverzoeken, beroep, Vlaamse herstelraad | |
| Hoofdstuk 7 | algemene beleidslijnen en omgevingshandhavingsprogramma (art. 19) | prioriteiten en planning van controles |
| Hoofdstuk 8 | opheffingen (art. 20), overgang (art. 21–23), inwerkingtreding (art. 25) | |
| Bijlage 1 | lijst van inbreuken in het kader van milieuhandhaving (art. 5; DABM, art. 16.6.6, §1) | onderscheid inbreuk en misdrijf bij een vastgesteld feit |
| Bijlage 2 | modaliteiten voor technische controles: monsters nemen en analyseren, metingen | metingen en analyses als waarnemingen |
| Bijlage 5, hoofdstuk 1 | algemene beleidslijnen voor GPBV-installaties en activiteiten met organische oplosmiddelen (rubriek 59): controleplan, routinematige en niet-routinematige controles, systematische evaluatie van de milieurisico's, herstel en beveiliging | aanleiding en type van een controle, risicoklasse |

Het [omgevingshandhavingsprogramma](https://publicaties.vlaanderen.be/view-file/54415) van 16 december 2022 geldt als handhavingsprogramma tot het wordt
vervangen (art. 22). Het programma steunt op DABM, art. 16.2.2, en VCRO, art. 6.1.3. Het bindt de
gewestelijke handhavingsactoren en loopt tot het wordt vervangen. Op 08/12/2026 vonden we geen
nieuw programma. Het jaarlijkse [omgevingshandhavingsplan](https://www.vlaanderen.be/publicaties/omgevingshandhavingsplan) van de afdeling Handhaving (laatst
februari 2026) is een plan van het departement, geen besluit van de Vlaamse Regering.

## 2. Regelgeving die de inspectie handhaaft

### Decreet algemene bepalingen inzake milieubeleid (DABM)

Decreet van 5 april 1995 houdende algemene bepalingen inzake milieubeleid.
[Codex](https://codex.vlaanderen.be/portals/codex/documenten/1002838.html) ·
[ELI](https://www.ejustice.just.fgov.be/eli/decreet/1995/04/05/1995035716/justel)

- **Titel V (Milieuvergunningen en milieuvoorwaarden)**: definities van exploitatie, inrichting,
  GPBV-installatie, indelingslijst (art. 5.1.1); omgevingsvergunningsplicht (art. 5.2.1);
  milieuvoorwaarden (art. 5.4); erkenningen (art. 5.6). Daarop steunen de begrippen exploitatie,
  installatie, vergunning en voorwaarde in de [thesaurus](https://milieuinfo.github.io/inspectie/begrippen/).
- **Titel XVI (Milieuhandhaving)**: somt de wetten en decreten op waarop de milieuhandhaving
  betrekking heeft (art. 16.1.1, §1) en verklaart het KVH erop van toepassing (§2). Definieert het
  milieuvoorschrift (art. 16.1.2, 7°), wijst de herstelinstanties aan (art. 16.1.3), laat
  beveiligingsmaatregelen ook toe bij een aanzienlijk risico zonder schending (art. 16.1.4) en
  onderscheidt misdrijven en inbreuken (hoofdstuk VI). De definities van art. 16.1.2, 1° tot 6°
  zijn sinds 1 april 2026 opgeheven.

### VLAREM

**VLAREM II**: besluit van de Vlaamse Regering van 1 juni 1995 houdende algemene en sectorale
bepalingen inzake milieuhygiëne.
[Codex](https://codex.vlaanderen.be/portals/codex/documenten/1003794.html) ·
[ELI](https://www.ejustice.just.fgov.be/eli/besluit/1995/06/01/1995035883/justel)

- **Deel 1 tot 6**: algemene en sectorale milieuvoorwaarden, die de inspectie controleert.
  Zelfcontrole en zelfcontroleprogramma (o.a. art. 4.1.8.1, 4.2.5.2.1 en 4.2.5.3.1).
- **Bijlage 1, indelingslijst** (art. 1.1bis/1): de lijst die de Vlaamse Regering vaststelt volgens
    DABM, art. 5.2.1, §1. Ze bestaat uit rubrieken die de inrichtingen en activiteiten omschrijven die
    ernstige risico's of hinder voor mens en milieu kunnen inhouden (DABM, art. 5.1.1, 7°). Een
    inrichting of activiteit die in de lijst staat, is een ingedeelde inrichting of activiteit
    (art. 5.1.1, 8°). Per rubriek geeft de lijst:
    - de **klasse** (kolom 3): eerste, tweede of derde klasse, van de grootste naar de minste risico's
      of hinder. Een ingedeelde inrichting is van de eerste klasse als minstens één onderdeel van de
      eerste klasse is (DABM, art. 5.2.1, §2 tot 5). De eerste en tweede klasse vragen
      een omgevingsvergunning, de derde klasse een meldingsakte (§6);
    - **opmerkingen** (kolom 4), o.a. **X** voor een GPBV-installatie (DABM, art. 5.1.1, 6°) en **Y**
      voor een BKG-installatie, en de adviesinstanties (VMM, OVAM, VEKA, …);
    - de verplichting tot een **milieucoördinator** (kolom 5), een **milieubeheersysteem** (kolom 6)
      en een **oriënterend bodemonderzoek** (kolom 7, VLAREBO).

    De indelingslijst staat sinds 23 februari 2017 in VLAREM II. Ze werd daar ingevoegd door het
    Omgevingsvergunningsbesluit (zie verder). Daarvoor stond ze in bijlage 1 van titel I van het
    VLAREM.

    Relevantie voor de applicatie: de rubrieken van een vergunning bepalen welke milieuvoorwaarden
    gelden. De klasse bepaalt welke toezichthouders bevoegd zijn (Omgevingshandhavingsbesluit,
    art. 6, §4: geen toezicht door bepaalde toezichthouders op inrichtingen van klasse 1). De
    vermelding X bepaalt of bijlage 5 van het Omgevingshandhavingsbesluit (controle op
    GPBV-installaties) van toepassing is. Rubriek 59 (organische oplosmiddelen) valt ook onder die
    bijlage. In de thesaurus: [*indelingslijst*](https://milieuinfo.github.io/inspectie/begrippen/#indelingslijst), [*inrichting*](https://milieuinfo.github.io/inspectie/begrippen/#inrichting), [*klasse*](https://milieuinfo.github.io/inspectie/begrippen/#klasse),
    [*GPBV-installatie*](https://milieuinfo.github.io/inspectie/begrippen/#gpbv_installatie), [*milieuvoorwaarde*](https://milieuinfo.github.io/inspectie/begrippen/#milieuvoorwaarde); voor de rubrieken met hun criteria en grenzen bestaat een ontwerpvocabularium
    (`vlaremrubrieken`).

**VLAREM III**: besluit van de Vlaamse Regering van 16 mei 2014 houdende bijkomende algemene en
sectorale milieuvoorwaarden voor GPBV-installaties ("titel III van het VLAREM").
[Codex](https://codex.vlaanderen.be/portals/codex/documenten/1024581.html) ·
[ELI](https://www.ejustice.just.fgov.be/eli/besluit/2014/05/16/2014035934/justel)

Neemt de BBT-conclusies van de Europese BREF's over als milieuvoorwaarden voor GPBV-installaties,
in uitvoering van de richtlijn industriële emissies (deel 2: algemene voorwaarden, waaronder
monitoring en informatieplicht; deel 3: per sector). De exploitant rapporteert de resultaten van de
monitoring jaarlijks via het jaarverslag (art. 2.3.1.3). Toezichthouders kunnen in sommige gevallen
een lagere meetfrequentie goedkeuren. VLAREM III bevat geen regels over de inspectie zelf: hoe GPBV-installaties
gecontroleerd worden (controleplan, routinematige en niet-routinematige controles), staat in
bijlage 5 van het Omgevingshandhavingsbesluit. Voor de applicatie is VLAREM III dus normstof: de
voorwaarden waaraan een controle bij een GPBV-installatie toetst.

**VLAREM I**: besluit van de Vlaamse Regering van 6 februari 1991 houdende vaststelling van het
Vlaams reglement betreffende de milieuvergunning ("titel I van het VLAREM"). **Opgeheven** op
23 februari 2017 door het Omgevingsvergunningsbesluit (art. 783, 1°). Oudere vergunningen en
teksten verwijzen nog naar "bijlage 1 van titel I van het VLAREM" voor de indelingslijst.

### Omgevingsvergunningsbesluit

Besluit van de Vlaamse Regering van 27 november 2015 tot uitvoering van het decreet van
25 april 2014 betreffende de omgevingsvergunning, in werking sinds 23 februari 2017.
[Codex](https://codex.vlaanderen.be/portals/codex/documenten/1026496.html) ·
[ELI](https://www.ejustice.just.fgov.be/eli/besluit/2015/11/27/2016035143/justel)

Regelt de procedure en de inhoud van de omgevingsvergunning en de melding. Het voegde de
indelingslijst in VLAREM II in en hief VLAREM I op.

### VLAREL

Besluit van de Vlaamse Regering van 19 november 2010 tot vaststelling van het Vlaams reglement
inzake erkenningen met betrekking tot het leefmilieu.
[Codex](https://codex.vlaanderen.be/portals/codex/documenten/1019973.html) ·
[ELI](https://www.ejustice.just.fgov.be/eli/besluit/2010/11/19/2011035078/justel)

Erkende laboratoria en deskundigen, wier metingen en verslagen de inspectie gebruikt.

### Omgevingsvergunningsdecreet

Decreet van 25 april 2014 betreffende de omgevingsvergunning.
[ELI](https://www.ejustice.just.fgov.be/eli/decreet/2014/04/25/2014036510/justel)

Vergunningen en vergunninghouder, waaraan een controle wordt getoetst. De applicatie gebruikt de
vergunningen via het AP Omgevingsvergunning.

### Vlaamse Codex Ruimtelijke Ordening (VCRO)

Vlaamse Codex Ruimtelijke Ordening van 15 mei 2009.
[Codex](https://codex.vlaanderen.be/portals/codex/documenten/1018245.html) ·
[ELI](https://www.ejustice.just.fgov.be/eli/decreet/2009/05/15/2009A35738/justel)

- Definities (art. 1.1.2 en 4.1.1), o.a. handeling en stedenbouwkundige handeling.
- Gewestelijke en gemeentelijke stedenbouwkundige inspecteur en herstelinstantie (art. 1.4.9).
- **Titel VI (Handhaving)**: het KVH is van toepassing op alle misdrijven en inbreuken (art. 6.1.2).
  De VCRO bepaalt nog welke gedragingen een stedenbouwkundig misdrijf (art. 6.2.1) of een inbreuk
  (art. 6.2.2) zijn.

### Seveso

Samenwerkingsakkoord van 16 februari 2016 tussen de Federale Staat, het Vlaamse Gewest, het Waalse
Gewest en het Brussels Hoofdstedelijk Gewest betreffende de beheersing van de gevaren van zware
ongevallen waarbij gevaarlijke stoffen zijn betrokken.
[ELI](https://www.ejustice.just.fgov.be/eli/samenwerkingsakkoord/2016/02/16/2016A12077/justel)

Omzetting van de Seveso III-richtlijn (2012/18/EU): definities van inrichting (art. 2) en
inspecties (art. 31 tot 33), waaronder het inspectieprogramma.

## 3. Opgeheven regelgeving (oude dossiers)

Sinds 1 april 2026 opgeheven, maar nog nodig om dossiers en stukken van vóór die datum te duiden.
Zulke procedures worden afgehandeld volgens de oude regels (KVH, art. 105–106). De nieuwe applicatie
maakt voorlopig alleen nieuwe dossiers.

| Opgeheven tekst | Opgeheven door |
|---|---|
| VCRO, titel VI zoals die gold tot 31/3/2026 (eigen procedures en definities van art. 6.1.1) | Implementatiedecreet van 26 april 2024 |
| DABM, art. 16.1.2, 1° tot 6°, en de eigen procedures van titel XVI | Implementatiedecreet van 26 april 2024 |
| Besluit van de Vlaamse Regering van 12 december 2008 tot uitvoering van titel XVI van het DABM (Milieuhandhavingsbesluit) | Omgevingshandhavingsbesluit, art. 20, 2° |
| Handhavingsbesluit Ruimtelijke Ordening van 9 februari 2018 | Omgevingshandhavingsbesluit, art. 20, 4° |
| Besluit van de Vlaamse Regering van 28 april 2000 betreffende de administratieve geldboete voor het overtreden van een stakingsbevel | Omgevingshandhavingsbesluit, art. 20, 1° |
| Kaderdecreet van 22 maart 2019 betreffende de bestuurlijke handhaving | KVH, art. 108 |

Begrippen uit de VCRO die verdwenen zijn, en hun opvolgers in het KVH:

| Opgeheven in de VCRO (tot 31/3/2026) | Vervangen door (KVH) |
|---|---|
| stakingsbevel (art. 6.4.4) | bestuurlijke beveiligingsbeslissing (art. 2, 4°); stakingsbevel bij verhindering van toezicht (art. 102) |
| last onder dwangsom (art. 6.4.14) | bestuurlijk herstelbevel, met dwangsom (art. 52) |
| bestuursdwang (art. 6.4.7) | bestuursdwang (art. 52) |
| minnelijke schikking (art. 6.4.19) | herstelschikking (art. 2, 16°) |
| verbalisant (art. 6.1.1, 8°) | toezichthouder (art. 2, 30°) |
| gewestelijke entiteit (art. 6.1.1, 2°) | beboetingsinstantie (art. 2, 3°) |
| Hoge Raad voor de Handhavingsuitvoering (art. 6.3.7) | Vlaamse herstelraad (Omgevingshandhavingsbesluit, art. 16); de Hoge Raad neemt waar tot de herstelraad is samengesteld (art. 21) |

## 4. Europese regelgeving

| Tekst | Relevantie |
|---|---|
| [Richtlijn 2010/75/EU](http://data.europa.eu/eli/dir/2010/75/oj) inzake industriële emissies (RIE), herzien bij [Richtlijn (EU) 2024/1785](http://data.europa.eu/eli/dir/2024/1785/oj) | milieu-inspecties bij GPBV-installaties; omgezet in bijlage 5 van het Omgevingshandhavingsbesluit. Zie ook de pagina [*Regelgevend kader* van RIE-IEPR](https://confluence.omgeving.vlaanderen.be/confluence/pages/viewpage.action?pageId=271193381) (BARIEPR) |
| [Richtlijn 2012/18/EU](http://data.europa.eu/eli/dir/2012/18/oj) (Seveso III) | inspecties bij Seveso-inrichtingen; omgezet in het samenwerkingsakkoord van 16 februari 2016 |
| [Verordening (EU) 2016/679](http://data.europa.eu/eli/reg/2016/679/oj), algemene verordening gegevensbescherming (AVG) | verwerking van persoonsgegevens van overtreders en belanghebbenden; beperking van rechten tijdens een onderzoek (KVH, art. 5, §3) |
| [Verordening (EU) nr. 910/2014](http://data.europa.eu/eli/reg/2014/910/oj) (eIDAS) | gekwalificeerde elektronische handtekening op bestuursdocumenten (KVH, art. 4) |

## 5. Algemene regelgeving over informatieverwerking

| Tekst | Relevantie |
|---|---|
| [Bestuursdecreet van 7 december 2018](https://www.ejustice.just.fgov.be/eli/decreet/2018/12/07/2018032457/justel) | beheersregels en bewaartermijnen (art. III.81, via KVH art. 6); openbaarheid van bestuur |
| [Decreet van 18 juli 2008 betreffende het elektronische bestuurlijke gegevensverkeer](https://www.ejustice.just.fgov.be/eli/decreet/2008/07/18/2008036273/justel) | Vlaamse Toezichtcommissie voor de verwerking van persoonsgegevens (KVH, art. 5, §3); gegevensuitwisseling (MAGDA) |

## 6. Gevolgen voor de applicatie

| Regel | Gevolg |
|---|---|
| KVH, art. 4, en Aansluitersbesluit, art. 1: elektronische opmaak met gekwalificeerde handtekening, digitaal klassement | processen-verbaal, verslagen van vaststelling en administratieve verslagen worden in de applicatie opgemaakt, elektronisch ondertekend en via het VHP bewaard en ter kennis gebracht; voor raadgevingen, waarschuwingen en controleverslagen is elektronische opmaak niet verplicht (keuze van de inspectie) |
| KVH, art. 7: kennisgeving met beveiligde zending | de applicatie volgt per ontvanger of de kennisgeving gelukt is (zie [Afstemming met het VHP](https://milieuinfo.github.io/inspectie/analyse/vhp-afstemming/)) |
| KVH, art. 77–79 en 81–83, en Aansluitersbesluit, art. 2 en 3: sanctieregister en maatregelenregister | gegevens die naar het VHP gaan; geen eigen register |
| Aansluitersbesluit, art. 8: toegang tot het digitaal klassement | processen-verbaal en verslagen van vaststelling van andere diensten zijn raadpleegbaar via het VHP, binnen de eigen bevoegdheid |
| KVH, art. 5: geheim van het opsporingsonderzoek, beperking van AVG-rechten | toegang tot dossiers en antwoorden op verzoeken van betrokkenen |
| KVH, art. 6, en Bestuursdecreet: bewaartermijnen | beheersregels nodig vóór de applicatie gegevens verwijdert |
| KVH, art. 105–107: overgangsrecht | oude dossiers behouden de oude begrippen; voorlopig buiten de scope van de applicatie |
| Omgevingshandhavingsbesluit, art. 6: bevoegdheidspakketten, beperking voor klasse 1 | rollen en rechten van toezichthouders |
| VLAREM II, bijlage 1: indelingslijst (rubriek, klasse, X/Y) | de rubrieken en de klasse van een exploitatie komen uit de vergunning; ze bepalen welke voorwaarden gelden, wie bevoegd is en of een controle onder bijlage 5 valt |
| Omgevingshandhavingsbesluit, bijlage 1: lijst van inbreuken | onderscheid inbreuk en misdrijf bij een vastgesteld feit |
| Omgevingshandhavingsbesluit, bijlage 5: controle op GPBV-installaties | controleplan, routinematige en niet-routinematige controles, risico-evaluatie |
| Omgevingshandhavingsbesluit, art. 19, en omgevingshandhavingsprogramma | handhavingsprioriteiten bij het plannen van controles |

## 7. Nagekeken

Nagekeken op 08/12/2026:

- **Aansluitersbesluit**: tekst opgehaald uit Justel en verwerkt in §1. Sinds 1 april 2026 gelden
  KVH, art. 4, 6 en 80 (art. 1), art. 77 tot 79 (art. 2) en art. 81 tot 83 (art. 3) voor het DABM
  en de VCRO. Raadgevingen, waarschuwingen en controleverslagen zijn uitgezonderd van de
  verplichte elektronische opmaak. [BAOHH](https://confluence.omgeving.vlaanderen.be/confluence/pages/viewpage.action?pageId=212457289) (juni 2024) beschrijft nog de oorspronkelijke versie.
- **VLAREM I**: opgeheven op 23 februari 2017 (Omgevingsvergunningsbesluit, art. 783, 1°).
- **VLAREM III**: alleen milieuvoorwaarden en monitoring voor GPBV-installaties, geen
  inspectieregels; die staan in bijlage 5 van het Omgevingshandhavingsbesluit.
- **Omgevingshandhavingsprogramma**: geen nieuw programma gevonden; dat van 16 december 2022
  geldt nog (Omgevingshandhavingsbesluit, art. 22).
