# UC95 — Stuk opladen en beheren

| | |
|---|---|
| Context | beide |
| Primaire actor | toezichthouder |
| Andere actoren | — |
| Trigger | de toezichthouder krijgt of maakt een stuk: een foto, een mail, een document van de exploitant |

Overzicht van de keten: [`analyse/use-cases.md`](../../../../analyse/use-cases.md).

**Ondersteunende use case:** start vanuit elke use case en verandert de toestand van de keten niet.
**Voorstel van de analyse (11/12/2026)**, af te stemmen met de business (beslisdocument, A16).

## Doel

Stukken en media opladen met hun gegevens, ze bekijken en ordenen, en ze koppelen aan waar ze over
gaan (stamdossier, aanleiding, controle, vaststelling, handhavingsdossier), zodat ze als bewijsstuk of
bijlage bruikbaar zijn.

## Begintoestand

Elke toestand.

## Hoofdscenario

1. De toezichthouder kiest *stuk opladen* vanuit het scherm waar hij werkt.
2. Hij laadt een of meer bestanden op, of neemt een foto met het toestel.
3. Hij geeft de gegevens van het stuk: soort, datum, omschrijving.
4. Het systeem koppelt het stuk standaard aan waar hij werkt; hij kan het ook aan andere elementen
   koppelen.
5. Het stuk verschijnt in de lijst van stukken van het dossier.

## Alternatieve en uitzonderingsscenario's

- Stukken bekijken en ordenen in de lijst van stukken; een verkeerd gekoppeld stuk loskoppelen.
- **Antwoord op een vraag om informatie** (UC06, 2b): opgeladen vanuit de vraag of de opvolgtaak, wordt
  het stuk automatisch gekoppeld aan de vraag, de controle en het stamdossier, en sluit de opvolgtaak
  vanzelf; stap 3 is voorgevuld (soort, datum van ontvangst).
- **Toestemming of machtiging tot betreding** van een bewoonde ruimte (Kaderdecreet, art. 18):
  opgeladen vanuit de open controle, meteen aan die controle gekoppeld.

## Eindtoestanden

Ongewijzigd.

## Gegevens

Stuk (bestand, soort, datum, omschrijving, auteur), koppelingen.

## Regelgeving

Zie UC09 voor stukken als bewijs (Kaderdecreet, art. 17: akte van bewaring, beslisdocument B16).

## VHP

Een stuk gaat pas naar het VHP als bijlage of bewijsstuk van een bestuursdocument (UC22), met de soort
stuk van het VHP.

## Bron

Storymap (Gliffy): *Stukken opladen met metadata*, *Stukkenlijst*, *Foto's en media opladen*,
*Mediabestanden bekijken en ordenen* ([`analyse/bronnen/storymap/`](../../../../analyse/bronnen/storymap/)).

## Open vragen

Beslisdocument A16.
