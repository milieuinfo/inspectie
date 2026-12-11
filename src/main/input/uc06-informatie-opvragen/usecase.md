# UC06 — Informatie opvragen en stukken koppelen

| | |
|---|---|
| Context | **beide** |
| Primaire actor | toezichthouder (TH1) |
| Andere actoren | exploitant of derde (levert informatie), TH2 |
| Trigger | de toezichthouder heeft informatie, documenten of zelfcontroledata nodig voor een controle, of ze komen binnen |

Overzicht van de keten: [`analyse/use-cases.md`](../../../../analyse/use-cases.md).

## Doel

Informatie en stukken bij een controle brengen: opvragen bij de exploitant of een derde, en wat
binnenkomt of al voorhanden is (stukken, zelfcontroledata, het zelfcontroleprogramma) aan de controle
koppelen, zodat het nagekeken kan worden (UC07) en vaststellingen erop kunnen steunen (UC09).

Dit is een stap binnen een controle, geen controle op zich en geen soort controle (beslisdocument,
B19), en ze geldt voor elke soort: bij een
administratieve controle is het de kern van het werk; bij een terreincontrole vóór het bezoek (bij
de voorbereiding) of erna, bij de verwerking op kantoor.

## Begintoestand

De controle is **gepland of open**: T02, T03, T04 of T05–T11. Niet meer na het afsluiten (UC12),
tenzij ze heropend wordt.

## Hoofdscenario

1. De toezichthouder opent de controle en kiest wat hij doet:
   - **informatie opvragen**: een vraag om informatie of documenten aan de exploitant of een derde,
     met een termijn (Kaderdecreet, art. 11) of met onmiddellijke voorlegging (art. 14);
   - **zelfcontrole nakijken**: de zelfcontroledata of het zelfcontroleprogramma van de exploitant
     inladen of koppelen (B6);
   - **stukken koppelen**: ontvangen of al aanwezige stukken aan de controle koppelen.
2. Bij een vraag om informatie registreert het systeem de vraag (ontvanger, inhoud, termijn) en maakt
   het een **opvolgtaak** met die termijn (UC24).
3. Het systeem koppelt de stukken of gegevens aan de controle. De toestand van de controle verandert
   niet.

## Alternatieve en uitzonderingsscenario's

- **2a. Opgevraagde informatie komt niet binnen** binnen de termijn: de opvolgtaak verschijnt in de
  werkvoorraad (UC94); weigering van medewerking kan een vaststelling worden (UC09).
- **2b. Opgevraagde informatie komt binnen**: de toezichthouder koppelt ze als stuk aan de controle
  (stap 1, *stukken koppelen*), de opvolgtaak wordt afgehandeld (UC93), en hij gaat verder met UC07 of
  UC09.

## Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| ongewijzigd (gepland, voorbereid of open), eventueel met een opvolgtaak | UC05 controle starten (als ze nog gepland is), UC07 inspectietype afhandelen, UC09 vaststelling registreren, UC24 termijnen bewaken |

## Gegevens

Vraag om informatie (ontvanger, termijn, inhoud), ontvangen stukken, zelfcontroledata, opvolgtaak.

## Regelgeving

- Kaderdecreet, art. 11 (inlichtingen vorderen binnen een door de toezichthouder bepaalde termijn) en
  art. 14 (onmiddellijke voorlegging van documenten vorderen).
- VLAREM II, art. 4.1.8.1, 4.2.5.2.1 en 4.2.5.3.1: zelfcontrole en zelfcontroleprogramma.

## VHP

Niet naar het VHP.

## Bron

Commit 37d20a8 ("Opvragen info externen is een stap binnen een controle"). De userflow *voorbereiding
controle* had "vraag informatie op" en "opvolging opvraging informatie" in de voorbereiding. Vroeger
een deel van de use case *administratieve controle starten*; afgesplitst toen die opging in UC05
(afspraak 11/12/2026), omdat informatie ook bij een terreincontrole opgevraagd wordt.

## Open vragen

In het [beslisdocument](../../../../analyse/beslisdocument.md): B6.
