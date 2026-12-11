---
begin: [T02, T03]
eind: [T05]
start: true
---

# UC06 — Administratieve controle starten

| | |
|---|---|
| Context | **kantoor** |
| Primaire actor | toezichthouder (TH1) |
| Andere actoren | exploitant of derde (levert informatie), TH2 |
| Trigger | een geplande administratieve controle, de zelfcontrole van een exploitant die nagekeken moet worden, of informatie die opgevraagd moet worden |

Overzicht van de keten: [`analyse/use-cases.md`](../../../../analyse/use-cases.md).

## Doel

Een controle zonder terreinbezoek openen: op basis van documenten, zelfcontroledata of opgevraagde
informatie. Ook een opvolgcontrole van actiepunten op basis van bewijsstukken is een administratieve
controle.

## Begintoestand

- **T02 controle gepland** (soort *administratief*), of
- **T03 controle voorbereid** (UC03), of
- **geen** (ad hoc, bv. bij het binnenkomen van een melding van uitvoering, UC25).

## Hoofdscenario

1. De toezichthouder selecteert de geplande controle of registreert een nieuwe, bij een stamdossier.
2. Hij bevestigt toezichthouder(s) en inspectietype(s) (standaardwaarden zoals in UC05).
3. Het systeem registreert de starttijd (standaard nu); de locatie is standaard de locatie van de
   exploitatie uit het stamdossier.
4. Hij kiest de aanpak:
   - **zelfcontrole nakijken**: de zelfcontroledata of het zelfcontroleprogramma van de exploitant
     inladen of koppelen;
   - **informatie opvragen bij externen**: een vraag om informatie of documenten versturen, met een
     termijn (Kaderdecreet, art. 11 en 14). Het systeem maakt een opvolgtaak (UC24);
   - **dossierstukken nakijken**: ontvangen stukken koppelen.
5. Het systeem opent de controle.

## Alternatieve en uitzonderingsscenario's

- **4a. Opgevraagde informatie komt niet binnen** binnen de termijn: de opvolgtaak verschijnt in de
  werkvoorraad (UC94); weigering van medewerking kan een vaststelling worden (UC09).
- **4b. Opgevraagde informatie komt binnen**: de toezichthouder koppelt ze als stuk aan de open
  controle en gaat verder met UC07 of UC09.

## Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| **T05 controle gestart** | UC07 inspectietype afhandelen, UC09 vaststelling registreren |

## Gegevens

Controle (soort *administratief* of *nakijken zelfcontrole*), vraag om informatie (ontvanger, termijn,
inhoud), ontvangen stukken, zelfcontroledata.

## Regelgeving

- Kaderdecreet, art. 11 (inlichtingen vorderen binnen een door de toezichthouder bepaalde termijn) en
  art. 14 (onmiddellijke voorlegging van documenten vorderen).
- VLAREM II, art. 4.1.8.1, 4.2.5.2.1 en 4.2.5.3.1: zelfcontrole en zelfcontroleprogramma.

## VHP

Niet naar het VHP.

## Bron

`vhp-afstemming.md` §3 (soorten controle: administratief, terrein, nakijken zelfcontrole) en commit
37d20a8 ("Opvragen info externen is een stap binnen een controle"). De userflow *voorbereiding
controle* had "vraag informatie op" en "opvolging opvraging informatie" in de voorbereiding.

## Open vragen

In het [beslisdocument](../../../../analyse/beslisdocument.md): B6.
