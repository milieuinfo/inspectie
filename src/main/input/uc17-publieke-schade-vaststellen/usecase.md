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
herstelprocedure). Elke inspecteur van het departement Omgeving is ook herstelinstantie (DABM, art.
16.1.3; afspraak 9/12/2026).

## Begintoestand

**T13 controle afgesloten met schending**, met vastgestelde feiten die al in een handhavingsdossier in
het VHP staan (**T17**), of tegelijk opgeladen worden. Een maatregelendossier verwijst naar de
VHP-id's van vastgestelde feiten.

## Hoofdscenario

1. De toezichthouder kiest de vastgestelde feiten (uit één handhavingsdossier).
2. Het systeem maakt een **maatregelendossier** of kiest een bestaand dossier bij dezelfde feiten (nul,
   één of meer per handhavingsdossier). Een maatregelendossier bevat alleen feiten uit dat
   handhavingsdossier en wordt pas aangemaakt als de feiten voor die publieke schade vastliggen: in het
   VHP liggen ze vast bij het aanmaken.
3. Hij beschrijft de **publieke schade**: omschrijving, datum van vaststelling.
4. Hij duidt aan of er **rechtstreekse impact op onroerende goederen** is (ja/nee) en, bij ja, of het een
   specifieke **gebouweenheid** betreft (dan een locatie van het soort gebouweenheid).
5. Het systeem registreert de publieke schade.

## Alternatieve en uitzonderingsscenario's

- **Dringend** (beveiliging): de toezichthouder kan een mondelinge beveiligingsbeslissing ter plaatse
  nemen en die binnen vijf werkdagen schriftelijk bevestigen (art. 67, UC18). De publieke schade wordt
  dan achteraf beschreven.

## Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| **T23 publieke schade vastgesteld** | UC18 beslissing over publieke schade opmaken |

## Gegevens

Maatregelendossier, publieke schade (omschrijving, datum, impact op onroerende goederen,
gebouweenheid), vastgestelde feiten.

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

De publieke schade gaat naar het VHP samen met de eerste beslissing erover (UC18 → UC22); ze krijgt geen
eigen bestuursdocument.

## Bron

`vhp-afstemming.md` §2 (keten van maatregelen). Userflow *pv opmaken*: "Bijkomstige instrumenten
opstellen: aanmaningen, herstelschikking, herstelbeslissing".

## Open vragen

Geen.
