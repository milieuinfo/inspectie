# UC06 — Informatie opvragen en zelfcontrole nakijken

| | |
|---|---|
| Context | **beide** |
| Primaire actor | toezichthouder (TH1) |
| Andere actoren | exploitant of derde (levert informatie), TH2 |
| Trigger | de toezichthouder heeft informatie, documenten of zelfcontroledata nodig voor een controle |

Overzicht van de keten: [`analyse/use-cases.md`](../../../../analyse/use-cases.md).

## Doel

Informatie bij een controle brengen: opvragen bij de exploitant of een derde, en de zelfcontrole van
de exploitant (de zelfcontroledata of het zelfcontroleprogramma) nakijken, zodat het nagekeken kan
worden (UC07) en vaststellingen erop kunnen steunen (UC09).

Dit is een stap binnen een controle, geen controle op zich en geen soort controle (beslisdocument,
B20), en ze geldt voor elke soort: bij een administratieve controle is het de kern van het werk; bij
een terreincontrole vóór het bezoek (bij de voorbereiding) of erna, bij de verwerking op kantoor.

Stukken opladen en koppelen gebeurt op één plaats, met UC95 (stuk opladen en beheren); deze use case
zorgt dat dat met zo weinig mogelijk handelingen kan: het stuk komt vanzelf op de juiste plaats.

## Begintoestand

De controle is **gepland of open**: T02, T03, T04 of T05–T11. Niet meer na het afsluiten (UC12),
tenzij ze heropend wordt.

## Hoofdscenario

1. De toezichthouder opent de controle en kiest wat hij doet:
   - **informatie opvragen**: een vraag om informatie of documenten aan de exploitant of een derde,
     met een termijn (Kaderdecreet, art. 11) of met onmiddellijke voorlegging (art. 14);
   - **zelfcontrole nakijken**: de zelfcontroledata of het zelfcontroleprogramma van de exploitant
     inladen of koppelen (B6).
2. Bij een vraag om informatie registreert het systeem de vraag (ontvanger, inhoud, termijn) en maakt
   het een **opvolgtaak** met die termijn (UC24).
3. De toestand van de controle verandert niet.

## Alternatieve en uitzonderingsscenario's

- **2a. Opgevraagde informatie komt niet binnen** binnen de termijn: de opvolgtaak verschijnt in de
  werkvoorraad (UC94); weigering van medewerking kan een vaststelling worden (UC09).
- **2b. Opgevraagde informatie komt binnen**: de toezichthouder laadt ze op vanuit de vraag om
  informatie of vanuit de opvolgtaak in de werkvoorraad, met één handeling (bestand opladen of erheen
  slepen; UC95). Het systeem koppelt het stuk automatisch aan de vraag, de controle en het
  stamdossier, en sluit de opvolgtaak meteen af; geen keuzescherm "waaraan koppelen?", tenzij de
  toezichthouder de koppeling zelf wil wijzigen. Daarna gaat hij verder met UC07 of UC09.

## Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| ongewijzigd (gepland, voorbereid of open), eventueel met een opvolgtaak | UC05 controle starten (als ze nog gepland is), UC07 inspectietype afhandelen, UC09 vaststelling registreren, UC24 termijnen bewaken, UC95 stuk opladen |

## Gegevens

Vraag om informatie (ontvanger, termijn, inhoud), zelfcontroledata, opvolgtaak; de ontvangen stukken
zelf zijn stukken van UC95, gekoppeld aan de vraag en de controle.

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
(afspraak 11/12/2026), omdat informatie ook bij een terreincontrole opgevraagd wordt. Stukken via UC95,
automatisch gekoppeld: afspraak 15/12/2026.

## Open vragen

In het [beslisdocument](../../../../analyse/beslisdocument.md): B6.
