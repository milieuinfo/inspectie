---
begin: [T02, T03, T04, T09, T10, T11]
eind: [T05]
start: true
---

# UC05 — Controle starten

| | |
|---|---|
| Context | **beide**: een terreincontrole op het terrein (bv. een bedrijfsbezoek; mobiel kan, registratie achteraf op een pc kan altijd), een administratieve controle op kantoor |
| Primaire actor | toezichthouder (TH1) |
| Andere actoren | TH2, belanghebbende (aanwezig, bij een terreincontrole) |
| Trigger | de toezichthouder komt aan op de locatie (terreincontrole) of begint aan het nakijken op kantoor (administratieve controle) |

Overzicht van de keten: [`analyse/use-cases.md`](../../../../analyse/use-cases.md).

## Doel

De controle openen: vastleggen wie, wanneer, waar en voor welke inspectietypes, zodat waarnemingen,
stukken en vaststellingen aan deze controle hangen. Er is één manier om een controle te starten,
voor elke soort; de soort bepaalt alleen de standaardwaarden en welke scenario's gelden.

Voorbereiding, terreinbezoek en verwerking op kantoor horen bij **één controle**: een terreincontrole
wordt op kantoor voorbereid (UC03, UC04), op het terrein gestart en beëindigd (UC10), en blijft open
voor de verwerking op kantoor (UC06, UC09, UC11) tot ze afgesloten wordt (UC12). Het
**terreinbezoek** is een deel van de terreincontrole, met een eigen begin (hier) en einde (UC10); een
terreincontrole heeft een of meer terreinbezoeken (beslisdocument, B19). Een controle die volledig
op kantoor gebeurt en alleen over stukken en gegevens gaat, is een **administratieve controle**; ook
een opvolgcontrole van actiepunten op basis van bewijsstukken. Er zijn geen andere soorten: het
nakijken van de zelfcontrole gebeurt binnen een controle (UC06; B20).

## Begintoestand

Eén van:
- **T02 controle gepland** of **T03 controle voorbereid** of **T04 monstername voorbereid** (alleen
  terreincontrole): gegevens uit de planning en voorbereiding worden voorgevuld, ook de soort;
- **geen**: een **ad-hoccontrole** (bv. bij toeval vastgesteld op het terrein, een losse vrachtwagen
  die opvalt, of bewijsstukken bij een melding van uitvoering die meteen nagekeken worden, UC25);
- **T09 terreinwerk beëindigd**, **T10** of **T11**: een volgend terreinbezoek bij een open
  terreincontrole (zie 1c);
- een **geplande ketentoezichtactie** (UC02, 3a): elk transport wordt een eigen controle (hoofdscenario
  B).

## Hoofdscenario A: een controle starten

1. De toezichthouder kiest *registreer controle*: hij **selecteert een geplande controle** of
   **registreert een nieuwe**, bij een stamdossier.
2. Hij **bevestigt de soort controle**: *terreincontrole* of *administratieve controle*. Bij een
   geplande controle ligt de soort vast in de planning (UC02, stap 3); bij een ad-hoccontrole kiest
   hij ze hier.
3. Hij **bevestigt de toezichthouder(s)**. Meerdere mogelijk; standaard: de ingelogde gebruiker + de
   planning, of de vorige invoer.
4. Hij **bevestigt de inspectietype(s)**. Standaard: de planning of de vorige inspectie.
5. Het systeem **registreert de starttijd** van de controle, en bij een terreincontrole ook het begin
   van het terreinbezoek: standaard nu (tijdstempel van het toestel).
6. Het systeem **registreert de locatie**:
   - terreincontrole: standaard de locatie van het mobiele toestel, met suggesties uit het
     stamdossier; optioneel op een kaart;
   - administratieve controle: standaard de locatie van de exploitatie uit het stamdossier.
7. De toezichthouder koppelt de **aanwezige of betrokken belanghebbenden** met hun hoedanigheid
   (standaard uit het stamdossier). Deze lijst is de standaard voor de vaststellingen (UC09).
8. Het systeem opent de controle.

## Hoofdscenario B: ketentoezicht, volgend transport

Bij **ketentoezicht** controleert de toezichthouder een keten, typisch van afvalstoffen (producent,
vervoerder, ontvanger of verwerker), vaak met een actie langs de weg of bij een verwerker: in korte
tijd veel transporten, elk met een andere vervoerder en producent. De **ketentoezichtactie** (werknaam,
beslisdocument B22) groepeert die transporten: ze is geen controle, heeft geen eigen vaststellingen of
verslag, en draagt alleen de planningsgegevens (dag, locatie, toezichthouders, inspectietypes). **Elk
transport is een eigen terreincontrole**, met één stamdossier, eigen vaststellingen en eigen stukken.

1. De toezichthouder opent de geplande ketentoezichtactie (UC02, 3a) en kiest *volgend transport*.
2. Het systeem maakt een nieuwe terreincontrole bij de actie, voorgevuld met de toezichthouders, de
   inspectietypes en de locatie van de actie (of van het vorige transport); de starttijd en het begin
   van het terreinbezoek zijn nu.
3. De toezichthouder kiest de **vervoerder** (de onderneming, niet de chauffeur) als stamdossier, met
   zoeken in de KBO (releaseplan, V15) of uit de vervoerders die eerder in de actie voorkwamen.
4. Hij koppelt de **producent** en de **ontvanger of verwerker** als belanghebbenden met hun
   hoedanigheid (standaard voor de vaststellingen, UC09). Het transportdocument inlezen om ze voor te
   vullen is een latere uitbreiding (releaseplan, V26).
5. Het systeem opent de controle. Liep er nog een terreinbezoek van het vorige transport, dan beëindigt
   het systeem dat automatisch (UC10) met als eindtijd de start van dit transport; die controle blijft
   open voor de verwerking op kantoor.
6. Aan het einde van de actie kiest de toezichthouder *actie beëindigen*: het systeem beëindigt het
   laatste terreinbezoek (UC10).

Een losse vrachtwagen die opvalt, zonder geplande actie, is een gewone ad-hoccontrole (hoofdscenario
A).

## Alternatieve en uitzonderingsscenario's

- **Terreincontrole achteraf registreren op een pc**: de toezichthouder geeft de starttijd en de
  locatie zelf in (de locatie standaard uit het stamdossier) en laadt foto's achteraf op (UC95).
  Mobiel gebruik is nooit verplicht (afspraak 11/12/2026; releaseplan, V14).
- **1a. Ad hoc, geen stamdossier**: de toezichthouder kiest of maakt het stamdossier (rechtspersoon,
  natuurlijke persoon of perceel), zoals in UC01, stap 2a; op het terrein ter plaatse.
- **2a. Soort wijkt af van de planning**: een geplande administratieve controle krijgt toch een
  terreinbezoek, of een geplande terreincontrole wordt volledig op kantoor afgehandeld. Hoe de soort
  dan verandert: beslisdocument, B21.

Alleen bij een **terreincontrole**:

- **1c. Volgend terreinbezoek** (bv. een inspectie over twee dagen): de toezichthouder kiest een open
  terreincontrole waarvan het vorige bezoek beëindigd is (T09, T10 of T11). Het systeem
  opent een nieuw terreinbezoek met zijn eigen begin en locatie (stappen 5 en 6); de controle zelf,
  haar starttijd en wat er al aan hangt, blijven. De toestand wordt weer T05.
- **Toezicht verhinderd**: de toezichthouder kan een vaststelling registreren (UC09) en een pv opmaken
  (Kaderdecreet, art. 9, §3 en art. 104) of een stakingsbevel bij verhindering nemen (art. 102,
  UC18).

## Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| **T05 controle gestart** | UC06 informatie opvragen en zelfcontrole nakijken, UC95 stuk opladen, UC07 inspectietype afhandelen, UC08 monstername uitvoeren (terrein), UC09 vaststelling registreren |

## Gegevens

Controle (soort *terrein* of *administratief*, starttijd, locatie, status *open*), terreinbezoek
(begin, locatie; alleen bij een terreincontrole, een of meer per controle), toezichthouders,
inspectietypes, belanghebbenden met hoedanigheid, stamdossier; bij ketentoezicht de
ketentoezichtactie waartoe de controle hoort.

## Regelgeving

- Kaderdecreet, art. 11 (medewerking, inlichtingen vorderen), art. 13 (identiteit opnemen), art. 15
  (vaststellingen ter plaatse, monsters, metingen), art. 18 (betreding; een bewoonde ruimte, ook een
  bedrijfsruimte met een privékarakter, alleen met voorafgaande schriftelijke toestemming of een
  machtiging van de politierechter, tussen 5 en 21 uur). De toestemming of machtiging is een stuk bij
  de controle (UC95): opgeladen vanuit de open controle, is ze er meteen aan gekoppeld.
- Seveso-samenwerkingsakkoord, art. 31–33: inspecties van Seveso-inrichtingen.

## VHP

Niet naar het VHP.

## Bron

Userflow *controle registreren* (samengevoegd): "Selecteer bestaande controle OF registreer nieuwe
controle → Bevestig toezichthouder(s) → Bevestig inspectietype(s) → Registreer starttijd → Registreer
locatie", met de standaardwaarden uit de notities. Samengevoegd met de vroegere use case
*administratieve controle starten* (afspraak 11/12/2026): één manier om een controle te registreren,
voor elke soort; de toezichthouder weet bij het plannen of hij op het terrein gaat. Terreinbezoek en
soorten controle: [beslisdocument](../../../../analyse/beslisdocument.md), B19 en B20 (beslist op
11/12/2026). Ketentoezicht als eigen hoofdscenario, met een actie en een controle per transport, en
het schrappen van de scenario's *meerdere locaties* (al per inspectietype en vaststelling, UC07 en
UC09) en *bewoonde ruimte*: afspraak 15/12/2026.

## Open vragen

In het [beslisdocument](../../../../analyse/beslisdocument.md): B21, B22.
