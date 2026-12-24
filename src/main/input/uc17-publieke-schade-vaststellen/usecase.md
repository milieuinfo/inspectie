---
begin: [T13, T17, T28]
eind: [T23]
---

# UC17 — Publieke schade vaststellen

| | |
|---|---|
| Context | kantoor |
| Primaire actor | toezichthouder als herstelinstantie (TH1) |
| Andere actoren | — |
| Trigger | een vastgesteld feit heeft publieke schade veroorzaakt of dreigt die te veroorzaken, en er moeten maatregelen komen |

Overzicht van de keten: [`analyse/use-cases.md`](../../../../analyse/use-cases.md).

## Doel

De publieke schade die uit vastgestelde feiten voortvloeit beschrijven in een **maatregelendossier**,
als basis voor een beslissing over maatregelen (aanmaning, herstelschikking, beveiliging,
herstelprocedure). Onze dienst is toezichthouder en herstelinstantie (DABM, art. 16.1.3); DBS
registreert in het VHP als onze eigen entiteit en houdt niet bij wie persoonlijk bevoegd is
(beslisdocument A14).

## Begintoestand

**T13 controle afgesloten met schending**, met vastgestelde feiten die al in een handhavingsdossier in
het VHP staan (**T17**), of tegelijk opgeladen worden. Een maatregelendossier verwijst naar de
VHP-id's van vastgestelde feiten. Ook **T28 overdracht aanvaard** (UC29): dan bestaat het
maatregelendossier al en vult de herstelinstantie het verder aan.

## Hoofdscenario

1. De toezichthouder kiest de vastgestelde feiten die tot dezelfde publieke schade leiden. Ze mogen
   uit meerdere handhavingsdossiers komen, ook van een andere entiteit, als we er in het VHP toegang toe
   hebben (de interne referentie van het feit; beslisdocument, C1).
2. Het systeem maakt een **maatregelendossier** of kiest een bestaand dossier bij dezelfde publieke
   schade. Een maatregelendossier heeft **precies één publieke schade**; nul, één of meer
   maatregelendossiers per handhavingsdossier. Vraagt één situatie verschillend herstel, dan zijn het
   afzonderlijke publieke schades, elk met een eigen maatregelendossier (eigen werkregel, 24/12/2026;
   bv. een loods zonder vergunning en bodemverontreiniging op hetzelfde terrein). Het wordt pas
   aangemaakt als de feiten voor die publieke
   schade vastliggen: in het VHP liggen ze vast bij het aanmaken. Het systeem vult ons dossiernummer als
   herstelinstantie in; het VHP neemt het niet over uit het handhavingsdossier.
3. Hij beschrijft de **publieke schade**: omschrijving (nieuw, of een kopie van de omschrijving van de
   feiten die hij aanpast) en datum van vaststelling. De publieke schade valt vaak samen met het feit,
   maar niet altijd: het feit kan ook de oorzaak van de schade zijn, of tot meer schade kunnen leiden.
4. Hij duidt aan of er **rechtstreekse impact op onroerende goederen** is (ja/nee) en, bij ja, of het
   alleen om een of enkele **gebouweenheden** gaat (ja) of om het perceel, de gemeenschappelijke delen
   of het hele gebouw (nee). Bij impact is minstens één **locatie** verplicht. Met impact verschijnt
   het dossier in het Vastgoedinformatieplatform, voor notarissen en vastgoedmakelaars.
5. Hij vult de publieke schade aan, standaard met een kopie uit de feiten die hij kan aanpassen:
   - de **vermoedelijke overtreders** en **andere belanghebbenden** (de latere adressanten);
   - de **parketten**;
   - de **rechtsbrononderdelen**;
   - de **locaties**;
   - de **stukken**: een handhavingsverzoek (type *Handhavingsverzoek*; UC32), een bestuursdocument, of het **advies van de Vlaamse
     Herstelraad** (positief of negatief) vóór een herstelvordering. Andere stukken (bv. een
     aanmaning) horen bij een beslissing, niet bij de publieke schade (UC18).
6. Het systeem registreert de publieke schade.

## Alternatieve en uitzonderingsscenario's

- **Dringend** (beveiliging): de toezichthouder kan een mondelinge beveiligingsbeslissing ter plaatse
  nemen en die binnen vijf werkdagen schriftelijk bevestigen (art. 67, UC18). De publieke schade wordt
  dan achteraf beschreven.
- **Feit van een andere entiteit zonder toegang**: de toezichthouder vraagt toegang aan, of het feit
  blijft buiten dit maatregelendossier (beslisdocument, A2 en C5).
- **Geen impact op onroerende goederen**: bv. een beveiligingsbevel aan een persoon, los van een plaats
  (het illegaal vangen van wilde dieren). Een locatie is dan niet verplicht.

## Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| **T23 publieke schade vastgesteld** | UC18 beslissing over publieke schade opmaken |

## Gegevens

Maatregelendossier (ons dossiernummer), publieke schade (omschrijving, datum, impact op onroerende
goederen, gebouweenheid), vastgestelde feiten (ook uit andere handhavingsdossiers), vermoedelijke
overtreders, andere belanghebbenden, parketten, rechtsbrononderdelen, locaties, stukken (advies van de
Vlaamse Herstelraad, handhavingsverzoek).

## Regelgeving

- Kaderdecreet, art. 47 (herstelplicht van de overtreder), art. 48 (integraal herstel: feitelijk of
  financieel), art. 63 (beveiligingsmaatregelen), art. 85 (rechtstreekse impact op onroerende goederen:
  overschrijving, informatie aan notaris en makelaar).
- DABM, art. 16.1.3: wie herstelinstantie is.

## VHP

| Payload | Verplichte velden |
|---|---|
| `PostMaatregelendossierDto` | `vastgesteldFeitIds` |
| `PostPubliekeSchadeDto` | `maatregelendossierId`, `omschrijving`, `rechtstreekseImpactOnroerendeGoederen`, `datumVaststelling` (+ `impactSpecifiekeGebouweenheid` bij impact) |

Aanvullen: `POST /aansluiter/v1/publieke-schades/{publiekeSchadeId}/…` met `vermoedelijke-overtreders`,
`andere-belanghebbenden`, `parketten`, `rechtsbrononderdelen`, `locaties` en `stukken`.

De publieke schade gaat naar het VHP samen met de eerste beslissing erover (UC18 → UC22); ze krijgt geen
eigen bestuursdocument.

## Bron

`vhp-afstemming.md` §2 (keten van maatregelen). Userflow *pv opmaken*: "Bijkomstige instrumenten
opstellen: aanmaningen, herstelschikking, herstelbeslissing". VHP-training *invoeren van maatregelen* (dia's 14–20,
35–47); schema *Maatregelendossier* van de business (niet gevalideerd).

## Open vragen

Geen.
