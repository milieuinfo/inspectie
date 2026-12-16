# UC96 — Handhavingsdossiers raadplegen

| | |
|---|---|
| Context | beide |
| Primaire actor | elke gebruiker van onze entiteit |
| Andere actoren | — |
| Trigger | de gebruiker zoekt een dossier, of een overzicht van dossiers |

Overzicht van de keten: [`analyse/use-cases.md`](../../../../analyse/use-cases.md).

**Ondersteunende use case:** verandert de toestand van de keten niet. **Voorstel van de analyse
(11/12/2026)**, af te stemmen met de business (beslisdocument, A16). De ruime inzage is beslist op
16/12/2026; de logging is een voorstel aan de functionaris voor gegevensbescherming (A17).

## Doel

Alle handhavingsdossiers van onze entiteit opzoeken en lezen, ook die buiten DBS geregistreerd werden
(UC31), en ze per provincie bekijken zoals handhaving georganiseerd is. Waar de werkvoorraad (UC94)
toont *wat ik moet doen*, toont deze use case *wat er is*.

## Begintoestand

Elke toestand.

## Hoofdscenario

1. De gebruiker zoekt of filtert op **provincie** (afgeleid uit de locatie van de feiten), **team** (als
   het dossier in DBS gestart werd), gemeente, toezichthouder of dossierverantwoordelijke, status,
   belanghebbende (naam, ondernemingsnummer) en dossiernummer.
2. Het systeem toont de dossiers met hun stand, hun herkomst (gestart in DBS of ingelezen) en het
   tijdstip van de laatste inlezing.
3. De gebruiker opent een dossier: feiten, locaties, belanghebbenden, stukken, beslissingen,
   termijnen, het stamdossier, en een verschil met het VHP als dat er is.
4. Het systeem **logt de raadpleging**: wie, welk dossier, wanneer; en ook elk stuk dat de gebruiker
   opent of downloadt, hier of elders in DBS. Zoekopdrachten en lijsten worden niet gelogd
   (beslisdocument, A17).

## Alternatieve en uitzonderingsscenario's

- **Ingelezen dossier zonder stamdossier**: de gebruiker koppelt het aan een stamdossier of maakt er
  een aan. DBS bewaart daarbij de VHP-id van de belanghebbende, zodat het volgende dossier over dezelfde
  belanghebbende automatisch gekoppeld wordt (UC31; beslisdocument, A10). Het INSZ staat niet op het
  scherm.
- **Verder werken**: vanuit het dossier start de gebruiker een stap in DBS (bv. een herstelbeslissing,
  UC19); vanaf dan maakt DBS taken voor die stap (UC31). Wie dat doet, volgt de werkafspraken van het
  releaseplan; de applicatie dwingt het niet af.

## Eindtoestanden

Ongewijzigd.

## Gegevens

Leest: handhavingsdossiers, feiten, locaties en provincie, belanghebbenden, stukken, beslissingen,
stamdossier. Bewaart: de log van raadplegingen (wie, welk dossier of stuk, wanneer), in te kijken door
functioneel beheer en, op vraag, de functionaris voor gegevensbescherming; bewaard zolang het
dossier, volgens de beheersregels (voorstel, A17).

## Regelgeving

AVG, art. 10 (gegevens over strafbare feiten, zoals in een pv of verslag van vaststelling): wie ze mag
inkijken en de log daarvan (beslisdocument, A17); AVG, art. 5 (opslagbeperking); Kaderdecreet, art. 6
(bewaartermijnen in de beheersregels).

## VHP

Geen rechtstreekse oproep: leest wat UC31 inlas.

## Bron

Afspraken over de inlezing en het raadplegen (11/12/2026); bespreking van 16/12/2026 (A17).

## Open vragen

In het [beslisdocument](../../../../analyse/beslisdocument.md): A16, A17.
