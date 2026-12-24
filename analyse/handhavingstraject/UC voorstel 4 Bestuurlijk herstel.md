# Voorstel use cases voor deelstroom 4 Bestuurlijk herstel

Uitwerking in tekst van tabblad *4 Bestuurlijk herstel* van
`Use flow handhavingstraject PV tot afsluiten_To Be.drawio` (KVH art. 52–55, 57, 70, 85, 98; OHB
art. 14). Status: **voorstel**, nog niet opgenomen in `inspectie/analyse/use-cases.md` en
`releaseplan.yml`.

## Uitgangspunt

Bestuurlijk herstel is in de inspectie-repo al goed gedekt:

- **UC18** start de herstelprocedure (soort *herstelprocedure*: de kennisgeving van het voornemen);
- **UC19** neemt de herstelbeslissing, met verweer en hoorzitting in het hersteldossier;
- **UC26 en UC30** registreren het beroep en de beroepsbeslissing.

Dit voorstel schrijft daarom de start van de herstelprocedure uit als **variant van UC18**
(UC18-B), zodat de deelstroom in tekst volledig is, en somt op wat er aan UC19 en de andere use
cases moet veranderen. UC19 zelf is herwerkt in een eigen voorstel:
[`UC voorstel 19 Herstelbeslissing.md`](UC%20voorstel%2019%20Herstelbeslissing.md) (feitelijk herstel
of financieel equivalent, herstelbevel of bestuursdwang, dwangsom of bestuursdwang bij
niet-naleving). Er is geen nieuwe use case nodig.

**Buiten scope: de geïntegreerde sanctie- en herstelbeslissing** (KVH art. 57, V22). De dienst
stemt niet in met geïntegreerde beslissingen; het herstel volgt altijd de eigen sporen.

Zelfde uitgangspunt als in de vorige voorstellen: **de toezichthouder beslist**, het systeem vult
voor en signaleert alleen waar het iets toevoegt.

## Koppeling use flow → use cases

| Stap in de use flow (lane) | Use case | Bestaand / nieuw / aan te passen |
|---|---|---|
| Herstel bestuurlijk afdwingen (HI) | UC18 | bestaand |
| Maak kennisgeving van het voornemen (intentiebrief): feiten, grondslag, maatregelen, kosten (HI) | **UC18-B** | variant uitgeschreven |
| Stel hersteldossier digitaal ter beschikking; verstuur met beveiligde zending (applicatie) | UC18-B, UC19 stap 1, UC23 | bestaand |
| Neem op in maatregelenregister of laat binnen 60 dagen overschrijven (applicatie) | UC22, UC24 | **aan te passen** (V11) |
| Schriftelijk verweer en/of vraag om hoorzitting, binnen 30 dagen (overtreder) | UC19 stap 2–3 | bestaand |
| Hoor de betrokkene; verslag of opname (HI) | UC19 stap 3 | **aan te passen**: uitnodiging |
| Hoorzitting gevraagd? (HI) | UC19 | bestaand (V8 al opgelost: beide optioneel) |
| Neem herstelbeslissing binnen 180 dagen: herstelbevel of bestuursdwang (HI) | UC19 | **herwerkt** (eigen voorstel) |
| Waarmerk uitvoerbaar; beteken; registreer in maatregelenregister (applicatie) | UC21, UC22, UC23 | bestaand |
| Beroep bij de minister binnen 20 dagen (overtreder) | UC30, UC26, UC24 | **aan te passen**: termijn en schorsing |
| Minister beslist binnen 90 dagen (RO: advies herstelraad); daarna Handhavingscollege (extern) | UC30 | bestaand |
| 8 Uitvoering opvolgen | UC24, UC25, UC36, UC35 | bestaand / voorgesteld |

---

## UC18-B — Herstelprocedure starten (variant van UC18)

| | |
|---|---|
| Context | kantoor |
| Primaire actor | toezichthouder als herstelinstantie (TH1) |
| Andere actoren | HHM (nalezen, ondertekenen), vermoedelijke overtreder (adressant) |
| Trigger | de herstelinstantie wil het herstel bestuurlijk opleggen: er is geen aanmaning gegeven, de termijn van een aanmaning of herstelschikking is verstreken (T21), of de overtreder wil niet herstellen |

Begin: **T23 publieke schade vastgesteld** of **T21 termijn verstreken**. Eind: **T14
bestuursdocument opgemaakt** (soort *herstelprocedure*: kennisgeving van het voornemen).

### Doel

De vermoedelijke overtreder op de hoogte brengen dat de herstelinstantie van plan is herstel
bestuurlijk op te leggen, met de feiten, de grondslag en de voorgenomen maatregelen, zodat hij zich
kan verweren (art. 53). Dit is de **kennisgeving van het voornemen**, in de praktijk de
*intentiebrief*.

### Hoofdscenario

1. De toezichthouder kiest bij de publieke schade **herstelprocedure starten**. Het systeem neemt de
   vastgestelde feiten, de rechtsbrononderdelen (de grondslag), de vermoedelijke overtreders als
   adressanten en, als er een aanmaning was, de niet-uitgevoerde actiepunten over.
2. Hij formuleert de **voorgenomen maatregelen** als actiepunten (feitelijk herstel, financieel
   herstel, inperkende maatregelen) en geeft aan of hij een **herstelbevel** of **bestuursdwang**
   overweegt, met de eventuele kosten. Het systeem stelt voor wat al in een eerdere aanmaning stond.
3. Het systeem voegt standaard toe:
   - dat de adressant binnen **30 dagen** een **schriftelijk verweer** kan indienen en een
     **hoorzitting** kan vragen, met een beveiligde zending (art. 53);
   - waar het **hersteldossier** digitaal ter inzage ligt (art. 53, §2).
4. Hij bewerkt de tekst; het systeem genereert de kennisgeving. Ze volgt de documentketen
   (UC20–UC23) en gaat met een **beveiligde zending** naar elke adressant.
5. Na de registratie in het VHP maakt het systeem per adressant een **hersteldossier** (UC19, stap 1)
   en bewaakt UC24 de termijn van 30 dagen voor het verweer en van 180 dagen voor de beslissing.

### Alternatieve en uitzonderingsscenario's

- **Impact op onroerend goed** (art. 85, V11): heeft de publieke schade een rechtstreekse impact op
  een onroerend goed (UC17), dan moet de kennisgeving binnen **60 dagen** overgeschreven worden op
  het hypotheekkantoor. Opname in het maatregelenregister vervangt die overschrijving (art. 85, §5).
  Het systeem kijkt na of de kennisgeving met impact in het VHP staat en signaleert het anders vóór
  dag 60 (UC24).
- **RO, herstelplicht vóór 1 maart 2018** (V21): dan zijn geen bestuurlijke herstelmaatregelen
  mogelijk. Het systeem toont een waarschuwing op basis van de datum van de feiten; de
  toezichthouder beslist. Alternatief: gerechtelijk herstel (tabblad 6).
- **Lopende aanmaning**: zolang de termijn loopt, kan geen herstelbeslissing genomen worden
  (art. 49). Het systeem waarschuwt; het houdt niets tegen. Een lopende herstelschikking (UC38)
  toont het systeem ook.
- **Tweede herstelprocedure** voor dezelfde publieke schade en adressant terwijl een eerste
  herstelbeslissing geldt: het systeem waarschuwt (zoals nu in UC18).
- **Bestuursdwang bij urgentie** (art. 52, tweede lid): bestuursdwang zonder voorafgaand
  herstelbevel. Hoe dat verloopt ten opzichte van de kennisgeving, staat bij de open punten.

### Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| **T14 bestuursdocument opgemaakt** (soort *herstelprocedure*) | UC20–UC23, daarna UC19 |

### Gegevens

Kennisgeving van het voornemen (datum, adressanten, publieke schade, feiten, grondslag), voorgenomen
maatregelen als actiepunten, overwogen vorm (herstelbevel of bestuursdwang), kosten, plaats van het
hersteldossier, termijn verweer, overschrijving of opname in het maatregelenregister.

### Regelgeving

KVH art. 49 (geen herstelbeslissing tijdens de termijn van een aanmaning), art. 52 (herstelbevel of
bestuursdwang; bestuursdwang bij urgentie), art. 53 (kennisgeving, hersteldossier, verweer en
hoorzitting binnen 30 dagen, beveiligde zending), art. 54 (beslissing binnen 180 dagen), art. 85,
§1 en §5 (overschrijving binnen 60 dagen of opname in het maatregelenregister); VCRO titel VI,
hfdst. III (geen bestuurlijk herstel bij een herstelplicht vóór 1 maart 2018).

### VHP

`PostPubliekeSchadeBeslissingDtoV2` met soort *herstelprocedure* (UC18); daarna
`PostHersteldossierDtoV2` per adressant (UC19).

---

## Aanpassingen aan bestaande use cases

| Use case | Aanpassing |
|---|---|
| UC18 | Verwijzen naar UC18-B voor de start van de herstelprocedure; waarschuwing bij een RO-herstelplicht vóór 1 maart 2018 (V21). |
| UC19 | Herwerkt in een eigen voorstel. Daarnaast, stap 2: bij een gevraagde hoorzitting maakt het systeem een voorgevulde **uitnodiging** (datum, plaats of videoverbinding) die via UC23 vertrekt. |
| UC22, UC24 | Bij een kennisgeving met impact op een onroerend goed nagaan of ze in het maatregelenregister staat; zo niet, signaal vóór dag 60 (art. 85; V11). |
| UC24 | Bewaken: 30 dagen verweer, 180 dagen beslissing (staat er al), 20 dagen beroep bij de minister. Tijdens een schorsend beroep tonen dat de herstelbeslissing geschorst is, behalve inperkende maatregelen en bestuursdwang buiten een herstelbevel (OHB art. 14). |
| UC26, UC30 | Beroep bij de minister: de beroepsbeslissing komt binnen 90 dagen; voor RO met advies van de Vlaamse herstelraad (stuk bij de beroepsbeslissing). |
| UC81 | Sjablonen voor de kennisgeving van het voornemen en de uitnodiging voor de hoorzitting. |
| releaseplan | Geen nieuwe use case voor deze deelstroom. |

## Open punten

Deze punten horen in `inspectie/analyse/beslisdocument.md`:

1. Bestuursdwang bij urgentie zonder herstelbevel (art. 52, tweede lid): volgt die toch de
   kennisgeving van het voornemen, of gaat hij rechtstreeks naar een herstelbeslissing van het type
   *bestuursdwang*?
2. Registreert het VHP een kennisgeving met impact op een onroerend goed automatisch in het
   maatregelenregister, zodat een overschrijving nooit nodig is? (V11)

De open punten over bestuursdwang en "steeds met dwangsom" (V9) staan in het voorstel van UC19.
