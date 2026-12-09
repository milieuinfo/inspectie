# UC92 — Taak registreren

| | |
|---|---|
| Context | beide |
| Primaire actor | toezichthouder, HHM, of het systeem |
| Andere actoren | de toezichthouder aan wie de taak wordt toegewezen |
| Trigger | er moet later iets gebeuren |

Overzicht van de keten: [`analyse/use-cases.md`](../../../../analyse/use-cases.md).

**Ondersteunende use case:** start vanuit elke use case en verandert de toestand van de keten niet.

## Doel

Een interne werkopdracht vastleggen, met een deadline en een prioriteit, gekoppeld aan waar ze over gaat.

## Begintoestand

Elke toestand.

## Hoofdscenario

1. De gebruiker (of het systeem, bv. UC01, UC04, UC22, UC23, UC24) maakt een taak: titel, omschrijving,
   deadline, prioriteit, bijzondere opdracht of voorwaarden.
2. Hij koppelt ze aan een aanleiding, controle, stamdossier, handhavingsdossier, maatregelendossier, …
   (standaard: het object van waaruit hij werkt).
3. Hij wijst ze toe aan een toezichthouder (standaard: zichzelf).
4. Het systeem registreert de taak met status *open*.

## Alternatieve en uitzonderingsscenario's

Geen.

## Eindtoestanden

Ongewijzigd; de taak verschijnt in de werkvoorraad (UC94).

## Gegevens

Taak (titel, omschrijving, deadline, prioriteit, status *open / gepland / afgerond*, datum open,
toezichthouder, koppeling).

## Regelgeving

Geen.

## VHP

Niet naar het VHP.

## Bron

Thesaurus en `thesaurus-voorstel.md` (taak: kan aan elk van die dingen hangen, 3/12/2026); userflows
("registreer taak" in voorbereiding en controle).

## Open vragen

Geen.
