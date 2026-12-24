# Use flow handhavingstraject: van PV tot afsluiten van het dossier

Toelichting bij `Use flow handhavingstraject PV tot afsluiten_To Be.drawio`.

## Bronnen en voorrang

1. **KVH**: Kaderdecreet van 14 juli 2023 over de handhaving van Vlaamse regelgeving. Voor milieu en
   ruimtelijke ordening van toepassing sinds 1 april 2026.
2. **DABM** titel XVI (art. 16.1.1 tot 16.1.5, 16.6.x) en **VCRO** titel VI (art. 1.4.9, 6.1.2,
   hoofdstuk III), met het uitvoeringsbesluit **Omgevingshandhavingsbesluit** (OHB, 23 mei 2025).
3. De tekening **Handhavingstraject - Dossierverloop** (VHP-HHD, VHP-MRD, VHP-HSD, VHP-SD).

Gebruikte versies: de teksten in `inspectie/analyse/bronnen/regelgeving/` (Codex, geconsolideerd
30/11/2026 tot 10/12/2026). Waar het dossierverloop afwijkt van de regelgeving, volgt de use flow de
regelgeving. Het verschil staat in de tekening in een roze kader (`Vx`) en in de tabel hieronder.

Tussen KVH en DABM/VCRO is er geen tegenspraak. DABM en VCRO verklaren het KVH van toepassing en
vullen het aan (wie herstelinstantie is, welke afdelingen van hoofdstuk 10 gelden, extra doel van
beveiliging, Vlaamse herstelraad).

## Opbouw

| Tabblad | Deelstroom | Belangrijkste artikels |
|---|---|---|
| 0 | Overzicht | |
| 1 | PV / VvV bezorgen en traject kiezen | KVH 4, 9, 38; Aansluitersbesluit 1, 8 |
| 2 | Beveiliging | KVH 63-68, 70, 102, 102/2; DABM 16.1.4 |
| 3 | Aanmaning | KVH 49, 50, 72 |
| 4 | Bestuurlijk herstel | KVH 52-55, 57, 70, 85, 98; OHB 14 |
| 5 | Herstelschikking | KVH 60-62, 85; OHB 12 |
| 6 | Gerechtelijk herstel | KVH 56, 69, 85; VCRO 6.3.1; OHB 16 |
| 7 | Bestuurlijke sanctionering (gezien vanuit de inspectie) | KVH 35-44, 57, 102/1 |
| 8 | Uitvoering opvolgen en dossier afsluiten | KVH 6, 51, 70-72, 85, 99-101 |

Lanes: toezichthouder (TH), herstelinstantie (HI), applicatie / VHP, overtreder / betrokkene,
externe instantie (parket, beboetingsinstantie, Vlaamse herstelraad, minister, rechter). Eén persoon
kan TH en HI zijn; de applicatie legt vast in welke hoedanigheid een stap gebeurt (zie V4). Stijl
zoals de bestaande use flows: handje = actie van een gebruiker, tandwiel = actie van de applicatie.

## Verschillen tussen regelgeving en dossierverloop

Soort: **afwijking** = het dossierverloop is strijdig met of onvolledig ten opzichte van de
regelgeving; **verfijning** = regelgeving maakt een onderscheid dat het dossierverloop niet maakt;
**praktijk** = keuze van de dienst die de regelgeving toelaat; **aandachtspunt** = na te gaan.

| Nr | Tabblad | Dossierverloop | Regelgeving | Soort |
|---|---|---|---|---|
| V1 | 0 | Keuzes sluiten elkaar uit: "Acuut gevaar? nee → Er is schade?" | Beveiliging, herstel en sanctionering lopen naast elkaar (KVH 59 §3, 64) | afwijking |
| V2 | 1 | "Eventueel een PV met onmiddellijke inning. Doet dOMG nog niet" | Mogelijk voor milieu (DABM 16.1.1 §2 → KVH 87); niet voor RO (VCRO 6.1.2 sluit hfdst. 10, afd. 2 uit; KVH 86) | verfijning, praktijk |
| V3 | 2 | Beveiliging: "er hoeft niet noodzakelijk een misdrijf/PV te zijn" | Klopt alleen voor milieu (DABM 16.1.4: aanzienlijk risico); voor RO alleen de doelen van KVH 63 §1 | verfijning |
| V4 | 2 | Bekrachtiging "indien niet opgelegd door een TH die ook HI is" | Beslissing van een TH vervalt na 14 dagen zonder bekrachtiging door een HI (KVH 67 §2); wie beide is, moet als HI beslissen | verfijning |
| V5 | 3 | Aanmaning door HI | KVH 49: HI. OHB bijlage 5 (GPBV) spreekt van "toezichthouders of herstelinstanties" die waarschuwen of aanmanen | aandachtspunt |
| V6 | 3 | "Attest van NIET uitvoering" | Bestaat niet; de HI deelt het resultaat van de controle mee. Enkel attest van uitvoering (KVH 72) | afwijking |
| V7 | 3 | Attest RO naar overtreder, gemeente en parket; MI enkel naar overtreder; aanmaning splitsen | KVH 72: melder en andere herstelplichtigen | praktijk |
| V8 | 4 | Verweer en hoorzitting als vaste opeenvolgende stappen | Beide optioneel, binnen 30 dagen; hoorzitting alleen op vraag (KVH 53) | afwijking |
| V9 | 4 | Herstelmaatregel "steeds met dwangsom" | Dwangsom óf bestuursdwang; bestuursdwang zonder bevel bij urgentie (KVH 52) | praktijk |
| V10 | 4 | Verzegelen als vorm van bestuurlijk herstel | Verzegeling hoort bij beveiliging (KVH 63 §4) of ambtshalve uitvoering (KVH 71 §1) | afwijking |
| V11 | 4 | Ontbreekt | Overschrijving kennisgeving op het hypotheekkantoor binnen 60 dagen bij impact op onroerend goed, of opname in maatregelenregister (KVH 85) | ontbreekt |
| V12 | 5 | Herstelschikking "kan de overtreder aanvragen" | Geen aanvraagprocedure; HI kan een schikking aangaan met overtreders of andere belanghebbenden (KVH 60) | verfijning |
| V13 | 5 | Goedkeuring door leidend ambtenaar (milieu) of herstelraad (RO); "herstelraad geeft advies" | Herstelraad **bekrachtigt** (RO); milieu: leidend ambtenaar (Vlaamse HI), college van burgemeester en schepenen (lokale HI), minister (> 500.000 euro) (OHB 12). Daarna authentieke akte (KVH 62 §1, 2°) | afwijking |
| V14 | 5 | Gemeentelijk stedenbouwkundig inspecteur "bv. burgemeester" | Burgemeester is een aparte herstelinstantie (VCRO 1.4.9) | afwijking |
| V15 | 6 | "Herstelvordering via het gerecht = herstelbevel? = stopzettingsbevel?" | Nee: herstelvordering is gerechtelijk (KVH 56), herstelbevel bestuurlijk (KVH 52), stakingsbevel is vervangen door een beveiligingsbeslissing (KVH 63-65, 102) | begrip |
| V16 | 6 | Herstelraad alleen bij herstelschikking | Bindend advies van de Vlaamse herstelraad vóór elke RO-herstelvordering en vóór ambtshalve uitvoering (VCRO 6.3.1; OHB 16) | ontbreekt |
| V17 | 8 | "Inning dwangsom door het uitvoerbaar waarmerken bij de deurwaarder" | De beslissende instantie waarmerkt zelf; betekening via deurwaarder of beveiligde zending; dwangsom verbeurt pas na betekening en verjaart na 6 maanden (KVH 70) | afwijking |
| V18 | 2 | Geen beroep in het dossierverloop | Handhavingscollege, 45 dagen (KVH 102/2). DABM 16.1.1 §2 en VCRO 6.1.2 noemen afdeling 13 maar niet afdeling 14 van hoofdstuk 10 (KVH 86) | aandachtspunt |
| V19 | 1 | TH beslist zelf over instrumenten op basis van de nota "kordate en empathische handhaving" | Waarschuwing "in overeenstemming met de algemene beleidslijnen" (KVH 10 §2, 76; OHB 19); PV pas als de termijn genegeerd wordt | verfijning |
| V20 | 1 | Vergunningsaanpassing geïnitieerd door de TH (enkel milieu) | KVH 9 §5 (afschrift) en 59 §3; procedure zelf in de omgevingsvergunningsregelgeving (niet nagekeken) | aandachtspunt |
| V21 | 4 | Ontbreekt | Geen bestuurlijke herstelmaatregelen voor RO als de herstelplicht vóór 1 maart 2018 ontstond (VCRO titel VI, hfdst. III) | ontbreekt |
| V22 | 4 | Ontbreekt | Geïntegreerde sanctie- en herstelbeslissing (KVH 57); beroep bij de minister binnen 20 dagen, schorsend behalve inperkende maatregelen en bestuursdwang (OHB 14) | ontbreekt |
| V23 | 7 | Info vloeit terug naar DOS/Klassie; notificaties naar centrale mailbox | KVH regelt dit niet; enkel het bestuurlijk sanctieregister (KVH 77-79) | praktijk |

## Open vragen voor de business

1. V18: geldt het beroep bij het Handhavingscollege (hfdst. 10, afd. 14) voor herstel- en
   beveiligingsbeslissingen in milieu en RO, of de Raad van State (KVH 55, 68)?
2. V5: mag een toezichthouder bij GPBV-installaties een aanmaning geven, of enkel een waarschuwing?
3. V4: neemt een medewerker die TH en HI is, een beveiligingsbeslissing standaard als HI?
4. V7 en V9: blijven "attest naar gemeente en parket" en "steeds met dwangsom" de werkwijze?
5. Welke afsluitcriteria (tabblad 8) gelden per traject, en wie sluit het dossier af?
