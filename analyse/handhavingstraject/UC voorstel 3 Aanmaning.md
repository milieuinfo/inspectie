# Voorstel use cases voor deelstroom 3 Aanmaning

Uitwerking in tekst van tabblad *3 Aanmaning* van
`Use flow handhavingstraject PV tot afsluiten_To Be.drawio` (KVH art. 48–50, 72, 82, 85). Status:
**voorstel**, nog niet opgenomen in `inspectie/analyse/use-cases.md` en `releaseplan.yml`.

## Uitgangspunt

Zoals bij beveiliging behoudt dit voorstel de generieke keten van `inspectie/`. Een aanmaning is
een **soort** beslissing in UC18, en de melding van uitvoering is UC25. De aanmaning zelf wordt
daarom geen nieuwe use case maar een uitgeschreven **variant van UC18** (UC18-A), met wat eigen is
aan de aanmaning.

Wat nergens beschreven staat, is het **attest van uitvoering**. UC09 sluit een actiepunt af en UC26
registreert de vervolgstap met "een stuk", maar wie dat stuk opmaakt, ondertekent en aan wie het
bezorgd wordt, staat nergens. Dat wordt een eigen use case, omdat hij ook geldt na een
herstelbevel, een herstelschikking of een vonnis (tabbladen 4, 5, 6 en 8): **UC36 Uitvoering
beoordelen en attest van uitvoering opmaken**, in
[`UC voorstel 36 Attest van uitvoering.md`](UC%20voorstel%2036%20Attest%20van%20uitvoering.md).

Zelfde uitgangspunt als bij UC34: **de toezichthouder beslist**, het systeem vult voor en signaleert
alleen waar het iets toevoegt.

## Koppeling use flow → use cases

| Stap in de use flow (lane) | Use case | Bestaand / nieuw / aan te passen |
|---|---|---|
| Herstelplicht vastgesteld (PV/VvV in klassement) | UC16, UC17 | bestaand |
| Maak aanmaning: regularisatie, feitelijk herstel, inperkende maatregelen, termijn, formaliteiten (HI) | **UC18-A** | variant uitgeschreven |
| Onderteken, verstuur en registreer in maatregelenregister (applicatie) | UC20, UC21, UC22, UC23 | bestaand |
| Bewaak termijn: geen herstelvordering of -beslissing; verjaring geschorst (applicatie) | UC24 | **aan te passen** |
| Meldt regularisatie of uitvoering met bewijzen (overtreder) | UC25 | bestaand |
| Controleer melding, eventueel ter plaatse met TH (HI) | UC25, UC05/UC09 (controle), **UC36** | bestaand + nieuw |
| Volledig uitgevoerd binnen termijn? (HI) | **UC36** | nieuw |
| Maak attest van uitvoering; bezorg aan melder en andere herstelplichtigen (TH/HI) | **UC36** | nieuw |
| Deel resultaat van de controle mee aan de melder (HI) | **UC36** | nieuw |
| Kies vervolg: bestuurlijk herstel (4), herstelschikking (5), gerechtelijk herstel (6) (HI) | UC18 | bestaand |
| 8 Afsluiten | UC26, UC28 | bestaand |

---

## UC18-A — Aanmaning opmaken (variant van UC18)

| | |
|---|---|
| Context | kantoor |
| Primaire actor | toezichthouder als herstelinstantie (TH1) |
| Andere actoren | HHM (nalezen, ondertekenen), overtreder (adressant) |
| Trigger | er is een herstelplicht vastgesteld en de herstelinstantie kiest om de overtreder eerst de kans te geven zelf te herstellen |

Begin: **T23 publieke schade vastgesteld**. Eind: **T14 bestuursdocument opgemaakt** (soort
*aanmaning*).

### Doel

De overtreder aanmanen om binnen een termijn te regulariseren, feitelijk te herstellen of
inperkende maatregelen te nemen, met zo weinig mogelijk invoer: de feiten, adressanten en locatie
komen uit het pv of verslag van vaststelling.

De aanmaning is **facultatief** (art. 49: "kan"). De herstelinstantie mag meteen naar bestuurlijk
of gerechtelijk herstel gaan, bv. als de overtreder niet wil herstellen of de schade onomkeerbaar
is.

### Hoofdscenario

1. De toezichthouder kiest bij de publieke schade **aanmaning**. Het systeem neemt de vastgestelde
   feiten, de belanghebbenden en de locatie over; de overtreders staan standaard als
   **adressanten**.
2. Hij kiest per actiepunt de **soort maatregel** (art. 49):
   - **regularisatie** (bv. een vergunning aanvragen);
   - **feitelijk herstel** (volledig, gelijkwaardig of gedeeltelijk);
   - **inperkende maatregelen** (de gevolgen beperken).

   Het systeem stelt actiepunten voor uit de vaststellingen; hij past alleen aan wat afwijkt.
3. Hij geeft per actiepunt de **uitvoeringstermijn** als duur en, waar nodig, de **formaliteiten**
   (bv. welke bewijzen de overtreder moet bezorgen).
4. Het systeem voegt standaard toe dat de overtreder de uitvoering moet **melden met bewijs**
   (art. 49, laatste lid) en hoe (UC25).
5. Hij bewerkt de tekst; het systeem genereert de aanmaning. Ze volgt de documentketen
   (UC20–UC23). Een aanmaning wordt **niet** uitvoerbaar gewaarmerkt: ze is geen titel (UC22).

### Alternatieve en uitzonderingsscenario's

- **2a. Financieel equivalent**: feitelijk herstel is niet mogelijk of kennelijk onevenredig. De
  toezichthouder kiest herstel bij financieel equivalent (art. 48); voor RO stelt het systeem het
  forfait uit OHB bijlage 4 voor.
- **2b. Aanmaning splitsen** (praktijk, V7): de toezichthouder maakt twee of meer aanmaningen voor
  dezelfde publieke schade, zodat later per aanmaning een (deel)attest van uitvoering kan volgen
  (UC36). Het systeem neemt de gegevens van de eerste over in de volgende.
- **Meerdere overtreders**: één aanmaning met alle adressanten, of één per adressant als de
  maatregelen verschillen. Het systeem stelt één aanmaning voor.
- **Herstelprocedure of -vordering tijdens de termijn**: zolang de termijn van de aanmaning loopt,
  kan geen herstelvordering ingesteld of herstelbeslissing genomen worden (art. 49). Het systeem
  waarschuwt in UC18; het houdt niets tegen.
- **GPBV-installatie** (V5): een toezichthouder die geen herstelinstantie is, geeft een
  waarschuwing (UC15), geen aanmaning.

### Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| **T14 bestuursdocument opgemaakt** (soort *aanmaning*) | UC20 nalezen door de HHM, daarna UC21–UC23 |

### Gegevens

Aanmaning (datum, adressanten, publieke schade), actiepunten (soort maatregel, omschrijving,
uitvoeringstermijn, formaliteiten), financieel equivalent (bedrag, forfait), verwijzing naar de
melding van uitvoering, bestuursdocument.

### Regelgeving

KVH art. 48 (feitelijk herstel, financieel equivalent), art. 49 (aanmaning: inhoud, termijn,
melding; geen herstelvordering of -beslissing tijdens de termijn), art. 50, §1, 4° (schorsing van
de verjaring), art. 82 (maatregelenregister); OHB bijlage 4 (forfaits RO).

### VHP

`PostPubliekeSchadeBeslissingDtoV2` met soort *aanmaning* (UC18).

---

## Aanpassingen aan bestaande use cases

| Use case | Aanpassing |
|---|---|
| UC18 | Verwijzen naar UC18-A voor de aanmaning; waarschuwen als een herstelprocedure of -vordering start terwijl een aanmaningstermijn loopt (art. 49). |
| UC24 | Bij een aanmaning tonen dat de verjaring van het herstel geschorst is zolang de termijn loopt (art. 50, §1, 4°). |
| UC81 | Sjabloon voor de aanmaning. |

De aanpassingen voor het attest van uitvoering staan in het voorstel van UC36.

## Open punten

Deze punten horen in `inspectie/analyse/beslisdocument.md`:

1. Blijft het splitsen van aanmaningen om deelattesten te kunnen geven de werkwijze? (V7)
2. Mag een toezichthouder bij GPBV-installaties een aanmaning geven, of enkel een waarschuwing? (V5)
