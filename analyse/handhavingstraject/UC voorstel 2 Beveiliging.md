# Voorstel use cases voor deelstroom 2 Beveiliging

Uitwerking in tekst van tabblad *2 Beveiliging* van
`Use flow handhavingstraject PV tot afsluiten_To Be.drawio` (KVH hoofdstuk 5, art. 63–70, 102,
102/2; DABM 16.1.4). Status: **voorstel**, nog niet opgenomen in `inspectie/analyse/use-cases.md`
en `releaseplan.yml`.

## Uitgangspunt

De keten in `inspectie/` heeft al generieke use cases voor beslissingen en documenten. Een
beveiligingsbeslissing is daar een **soort** beslissing in UC18, geen aparte keten. Dit voorstel
behoudt dat: elke stap van de use flow wordt gekoppeld aan een bestaande use case. Alleen wat
nergens past, wordt een nieuwe use case:

- **UC33 Mondelinge beveiligingsbeslissing ter plaatse nemen**: het geval van spoed op het terrein;
- **UC34 Beveiligingsmaatregel evalueren en opheffen**: de lus "maatregel nog nodig en actueel?".

De invordering van een verbeurde dwangsom is een eigen use case, omdat ze ook bij herstel en
herstelschikking voorkomt: **UC35 Verbeurde dwangsom opleggen en invorderen**, in
[`UC voorstel 35 Dwangsom.md`](UC%20voorstel%2035%20Dwangsom.md).

Dezelfde afspraken als in `inspectie/analyse/use-cases.md` gelden (A1–A7): één actor, één zitting,
één resultaat; aansluiting via toestanden T01–T28.

## Koppeling use flow → use cases

| Stap in de use flow (lane) | Use case | Bestaand / nieuw / aan te passen |
|---|---|---|
| Acuut gevaar of aanzienlijk risico vastgesteld (TH) | UC09 vaststelling, UC17 publieke schade | bestaand |
| Spoed laat voorafgaand horen toe? (TH) | UC18 (horen vooraf) of UC33 (spoed) | bestaand + nieuw |
| Hoor de adressant (TH) | UC18, alternatief *Horen vóór een beveiligingsbeslissing* | bestaand |
| Leg maatregel mondeling op; noteer reden van spoed (TH) | **UC33** | nieuw |
| Bevestig mondelinge beslissing schriftelijk binnen 5 werkdagen (TH) | UC18 (soort beveiligingsbeslissing, *mondeling: ja*), UC24 | bestaand |
| Maak beveiligingsbeslissing: bevel of bestuursdwang (TH) | UC18 | bestaand |
| Verzegel indien nodig (TH) | UC18 stap 5 (verzegeling) en UC33 | bestaand |
| Genomen in hoedanigheid van TH? (applicatie) | UC18 stap 6 *bekrachtiging nodig?* | bestaand |
| Waarmerk uitvoerbaar, onderteken, verstuur met beveiligde zending (applicatie) | UC20, UC21, UC22 (stap 9), UC23 | bestaand |
| Samenvatting afficheren (optioneel) (applicatie) | UC23 | **aan te passen**: afficheren als manier van bekendmaken toevoegen |
| Bekrachtig binnen 14 dagen, anders vervalt de beslissing (HI) | UC29 | bestaand |
| Afschrift bekrachtiging binnen 2 werkdagen; maatregelenregister (applicatie) | UC29 stap 5, UC22, UC23 | bestaand |
| Wijzig of handhaaf; dwangsom of bestuursdwang (HI) | UC34 (wijzigen), UC18 (nieuwe beslissing) | nieuw |
| Ontvangt beslissing; beroep binnen 45 dagen (overtreder) | UC30 (beroep aangetekend), UC26, UC24 | bestaand |
| Voert maatregel uit en meldt de uitvoering (overtreder) | UC25 | bestaand |
| Bevel niet nageleefd: verbeurde dwangsom invorderen (HI) | UC35 (eigen voorstel) | nieuw |
| Controleer melding / situatie ter plaatse (HI) | UC25, UC02 (opvolgcontrole) | bestaand |
| Maatregel nog nodig en actueel? Hef maatregel en verzegeling op (HI) | **UC34** | nieuw |
| Stakingsbevel bij verhindering van toezicht (TH, art. 102) | UC05 alternatief, UC33 | bestaand + nieuw |
| Gerechtelijke beveiliging via de voorzitter van de rechtbank (HI, art. 69) | UC30 | bestaand |
| Vervolg: 3 Aanmaning, 4–6 herstel of 8 Afsluiten | UC17, UC18, UC28 | bestaand |

---

## UC33 — Mondelinge beveiligingsbeslissing ter plaatse nemen

| | |
|---|---|
| Context | terrein (achteraf op kantoor registreren mag, A5) |
| Primaire actor | toezichthouder (TH1) |
| Andere actoren | adressant (krijgt de beslissing mondeling; voert een bevel zelf uit), TH2 (getuige, optioneel), aannemer of politie (voert bestuursdwang mee uit, optioneel) |
| Trigger | tijdens een controle stelt de toezichthouder acuut gevaar of een aanzienlijk risico vast en er is geen tijd om eerst schriftelijk te beslissen |

Begin: **T08 vaststelling geregistreerd** (of T05 controle gestart bij verhindering van toezicht).
Eind: **T23 publieke schade vastgesteld**, met een mondelinge beveiligingsbeslissing in concept en
een termijn van vijf werkdagen.

### Doel

Een beveiligingsmaatregel ter plaatse mondeling opleggen en meteen vastleggen wat nodig is voor de
schriftelijke bevestiging, zodat die binnen vijf werkdagen kan volgen zonder alles opnieuw in te
geven.

### Twee varianten: bevel of bestuursdwang

KVH art. 65 kent twee vormen van beveiligingsbeslissing. Het onderscheid is **wie de maatregel
uitvoert**:

| | Beveiligingsbeslissing **bevel** | Beveiligingsbeslissing **bestuursdwang** |
|---|---|---|
| Wie voert uit | de geadresseerde, zelf | de toezichthouder, zelf of via een aannemer, op kosten van de overtreder |
| Wanneer | de geadresseerde kan en wil de maatregel zelf nemen (bv. een installatie stilleggen, een lozing stoppen) | het risico is te groot om op de geadresseerde te wachten, de geadresseerde is er niet of weigert |
| Inhoud | maatregel als actiepunt met een **uitvoeringstermijn** (vaak onmiddellijk); **dwangsom** optioneel, bij niet-naleving | de **handelingen** die de toezichthouder uitvoert of liet uitvoeren (bv. verzegelen, afsluiten, wegnemen), met datum, tijdstip en wie ze uitvoerde; de **kosten** die verhaald worden |
| Adressanten | verplicht in DBS: aan hen wordt het bevel gericht | de overtreder aan wie de kosten worden verhaald, en wie geïnformeerd moet worden |
| Opvolging | melding van uitvoering (UC25), controle; bij niet-naleving verbeurt de dwangsom (UC35) of volgt alsnog bestuursdwang | kosten invorderen (UC26); geen melding van uitvoering nodig, want de maatregel is al uitgevoerd |
| VHP | `bestuursdwang: nee`, `dwangsom.aanwezig` volgens de keuze | `bestuursdwang: ja` |

### Hoofdscenario

1. De toezichthouder kiest bij de vaststelling **beveiligen**. Het systeem neemt het stamdossier,
   de locatie, het tijdstip en de betrokken belanghebbenden over uit de controle.
2. Hij duidt de **reden van spoed** aan die voorafgaand horen verhindert (verplicht; art. 67, §1).
3. Hij kiest **bevel** of **bestuursdwang** (zie tabel). Het instrument van de business volgt uit die
   keuze als standaard (bv. *beveiligingsbevel met dwangsom*, *bestuursdwang beveiliging*).
4. Bij een **bevel**:
   1. Hij kiest de **adressanten** aan wie hij het bevel mondeling meedeelt.
   2. Hij formuleert de **maatregel** (stopzetting, verbod, inperkende maatregel) als actiepunt met
      een **uitvoeringstermijn**.
   3. Hij kiest of er een **dwangsom** is, met het bedrag (standaard volgens het instrument).
5. Bij **bestuursdwang**:
   1. Hij registreert de **handelingen** die hij uitvoert of liet uitvoeren, met datum, tijdstip en
      uitvoerder (de toezichthouder zelf, een collega, een aannemer, de politie). Foto's zijn
      optioneel.
   2. Hij duidt de **overtreder** aan aan wie de kosten worden verhaald, en eventueel andere
      belanghebbenden die geïnformeerd worden.
   3. Hij noteert de **kosten** die al bekend zijn; de rest kan later (UC26).
6. Hij registreert of er **verzegeld** werd, met een korte omschrijving en eventueel foto's
   (art. 63, §4). Bij bestuursdwang is verzegelen vaak de handeling zelf: het systeem neemt die dan
   over uit stap 5.
7. Hij legt het **tijdstip van uitspreken** vast. Een mondelinge beslissing is meteen uitvoerbaar;
   termijnen lopen vanaf dat moment (art. 70, §2 en §3).
8. Het systeem maakt het maatregelendossier en de publieke schade aan (zoals UC17) en een concept
   van de schriftelijke beveiligingsbeslissing (bevel of bestuursdwang) met *mondelinge beslissing:
   ja* (UC18).
9. Het systeem zet een taak *schriftelijk bevestigen* in de werkvoorraad, met als einddatum vijf
   werkdagen na het uitspreken (UC24).

### Alternatieve en uitzonderingsscenario's

- **2a. Toch gehoord ter plaatse**: de adressant werd wel gehoord. De toezichthouder registreert een
  **hoorzitting** (datum, plaats, korte neerslag) bij de beslissing in plaats van een reden van spoed.
- **3a. Stakingsbevel bij verhindering van toezicht** (art. 102): een bevel omdat het toezicht
  verhinderd wordt. Het systeem vermeldt dat het bevel opgeheven moet worden zodra de verhindering
  stopt, en maakt een taak *verhindering opgeheven?*.
- **4a. Bevel niet nageleefd**: de geadresseerde voert het bevel niet uit binnen de termijn. De
  toezichthouder kan alsnog zelf ingrijpen: een nieuwe beveiligingsbeslissing **bestuursdwang**
  (deze use case of UC18), naast het invorderen van een eventuele dwangsom (UC35).
- **5a. Bevel en bestuursdwang samen**: de toezichthouder verzegelt meteen zelf (bestuursdwang) en
  beveelt de geadresseerde om daarnaast zelf iets te doen (bv. afval afvoeren). Hij registreert
  beide; het systeem maakt twee concepten van beslissingen, want het VHP kent per beslissing één
  waarde voor `bestuursdwang`.
- **3b. Milieu zonder schending** (DABM 16.1.4): een beveiliging is mogelijk bij een aanzienlijk
  risico, ook zonder misdrijf, inbreuk of normschending. Voor RO niet: daar moet er een doel van
  KVH art. 63, §1 zijn. Het systeem toont dat onderscheid bij de keuze van het domein.
- **Geen mobiel toestel**: de toezichthouder registreert alles achteraf op kantoor; tijdstip en
  locatie worden ingegeven in plaats van overgenomen van het toestel (A5).

### Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| **T23 publieke schade vastgesteld**, met een concept van de schriftelijke bevestiging | UC18 (bevestigen), daarna UC20–UC23 |

### Gegevens

Reden van spoed, vorm (bevel of bestuursdwang), instrument, verzegeling (ja/nee, omschrijving,
foto's), tijdstip van uitspreken, mondelinge beslissing (ja), hoorzitting ter plaatse, taak
*schriftelijk bevestigen* (einddatum). Bij een bevel: adressanten, maatregelen als actiepunten met
uitvoeringstermijn, dwangsom (ja/nee, bedrag). Bij bestuursdwang: uitgevoerde handelingen (datum,
tijdstip, uitvoerder, foto's), overtreder voor de kosten, kosten.

### Regelgeving

KVH art. 63 (doelen en maatregelen; §4 verzegeling), art. 65 (dwangsom of bestuursdwang), art. 67,
§1 (horen, spoed, mondeling, schriftelijke bevestiging binnen vijf werkdagen), art. 70, §2 en §3
(meteen uitvoerbaar, termijn vanaf het uitspreken), art. 102 (stakingsbevel bij verhindering);
DABM art. 16.1.4.

---

## UC34 — Beveiligingsmaatregel evalueren en opheffen

| | |
|---|---|
| Context | kantoor (de controle zelf gebeurt eventueel op het terrein, UC02/UC05) |
| Primaire actor | toezichthouder als herstelinstantie (TH1) |
| Andere actoren | HHM (nalezen, ondertekenen), adressant (meldt uitvoering, krijgt de opheffing) |
| Trigger | de toezichthouder oordeelt dat de maatregel niet meer nodig of actueel is; het systeem kan hem daarop wijzen (melding van uitvoering, latere herstelbeslissing, einde van een verhindering van toezicht) |

Begin: **T22 uitvoering gemeld** of **T24 vervolgstap geregistreerd** bij een beveiligingsbeslissing.
Eind: **T14 bestuursdocument opgemaakt** (opheffing of wijziging), of geen wijziging.

### Doel

Een beveiligingsmaatregel opheffen of wijzigen zodra de toezichthouder oordeelt dat hij niet meer
nodig of niet meer actueel is. Een beveiligingsmaatregel is tijdelijk (art. 64).

### Uitgangspunt: de toezichthouder beslist

Of een maatregel nog nodig is, is een oordeel van de toezichthouder. Het systeem schrijft geen
beoordelingsstappen, verplichte velden of motieven voor. Het ondersteunt alleen waar het iets
toevoegt:

| Het systeem doet | Het systeem doet niet |
|---|---|
| de geldende beveiligingsmaatregelen met één klik tonen bij het dossier | een verplichte beoordeling of checklist opleggen |
| een **signaal** geven als er een aanleiding is: melding van uitvoering (UC25), een latere herstelbeslissing (art. 64), een stakingsbevel bij verhindering (art. 102) | periodiek vragen of de maatregel nog nodig is |
| het bestuursdocument **voorinvullen** met de gegevens van de oorspronkelijke beslissing | gegevens laten herhalen die al bekend zijn |
| de documentketen en het VHP afhandelen (UC20–UC23, UC26) | een aparte registratie vragen als de maatregel gewoon blijft |

### Hoofdscenario

1. De toezichthouder kiest bij een geldende beveiligingsmaatregel **opheffen** of **wijzigen**,
   vanuit het dossier of vanuit een signaal in de werkvoorraad.
2. Het systeem genereert het bestuursdocument *opheffing* of *wijziging van de
   beveiligingsbeslissing*, voorgevuld met de oorspronkelijke beslissing, de adressanten en de
   verzegeling. Bij opheffen staat *verzegeling opheffen* standaard aan.
3. De toezichthouder past enkel aan wat afwijkt (bv. een nieuwe termijn of maatregel bij een
   wijziging) en bevestigt.
4. Het document volgt de documentketen (UC20–UC23); in het VHP wordt het een vervolgstap
   *opheffing* of *hervorming* (UC26).

### Alternatieve en uitzonderingsscenario's

- **Handhaven**: de toezichthouder doet niets. Er is geen registratie nodig. Een signaal kan hij met
  één klik wegklikken (UC93).
- **Herstelbeslissing genomen**: een latere herstelbeslissing heft een strijdig
  beveiligingsbevel van rechtswege op (art. 64). Het systeem signaleert het; de toezichthouder kiest
  of hij de opheffing nog uitdrukkelijk meedeelt.
- **Stakingsbevel bij verhindering**: dat moet meteen opgeheven worden als de verhindering stopt
  (art. 102). Het systeem signaleert het via de taak uit UC33 (3a).
- **Maatregel niet uitgevoerd**: dat is geen opheffing. De toezichthouder kiest zelf een vervolg in
  UC35 (dwangsom invorderen) of UC26 (bestuursdwang, titel naar de gerechtsdeurwaarder).
- **Beroep hangende** (art. 102/2): het systeem toont dat er een beroep loopt (UC30), zonder de
  opheffing tegen te houden.

### Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| **T14 bestuursdocument opgemaakt** (soort *opheffing* of *wijziging van de beveiligingsbeslissing*) | UC20 nalezen door de HHM |
| maatregel gehandhaafd (niets geregistreerd) | — |

### Gegevens

Opheffing of wijziging (datum, opheffing verzegeling, bij wijziging de nieuwe maatregelen),
bestuursdocument. De overige gegevens komen uit de oorspronkelijke beveiligingsbeslissing. Geen
apart beoordelingsrecord.

### Regelgeving

KVH art. 63, §4 (verzegeling), art. 64 (wijzigen, opheffen; latere herstelbeslissing heft een
strijdig bevel op), art. 72 (melding en controle van de uitvoering), art. 102 (opheffing van het
stakingsbevel), art. 102/2 (beroep).

---

## Aanpassingen aan bestaande use cases

| Use case | Aanpassing |
|---|---|
| UC18 | Verwijzen naar UC33 voor de mondelinge beslissing ter plaatse; het concept uit UC33 overnemen bij de schriftelijke bevestiging, zonder opnieuw in te geven. |
| UC23 | Afficheren van een samenvatting als bijkomende, optionele manier van bekendmaken (art. 67, §1), naast de beveiligde zending. |
| UC24 | De termijnen van beveiliging samen tonen: vijf werkdagen (bevestiging), veertien dagen (bekrachtiging), 45 dagen (beroep). De eerste twee staan er al. |
| UC26 | Een vervolgstap *opheffing* of *hervorming* van een beveiligingsbeslissing kan vertrekken vanuit UC34. |
| releaseplan | UC33 en UC34 toevoegen, in dezelfde release als UC18 (soort beveiligingsbeslissing) en UC29. |

De aanpassingen voor de dwangsom staan in het voorstel van UC35.

## Open punten

Deze punten horen in `inspectie/analyse/beslisdocument.md`:

1. Moet de mondelinge beslissing ter plaatse mobiel geregistreerd kunnen worden, of volstaat
   achteraf op kantoor (A5)?
2. Geldt het beroep bij het Handhavingscollege (art. 102/2) voor beveiligingsbeslissingen in milieu
   en RO, of de Raad van State (art. 68)? (V18)
3. Neemt een medewerker die TH en HI is, een beveiligingsbeslissing standaard als HI, zodat er geen
   bekrachtiging nodig is? (V4)
4. Wie verwijdert de zegels bij een opheffing, en hoe wordt dat vastgelegd?