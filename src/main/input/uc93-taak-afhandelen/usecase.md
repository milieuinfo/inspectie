# UC93 — Taak afhandelen

| | |
|---|---|
| Context | beide |
| Primaire actor | toezichthouder aan wie de taak is toegewezen |
| Andere actoren | HHM (herverdelen) |
| Trigger | de toezichthouder neemt een taak op uit de werkvoorraad |

Overzicht van de keten: [`analyse/use-cases.md`](../../../../analyse/use-cases.md).

**Ondersteunende use case:** start vanuit de werkvoorraad en verandert de toestand van de keten niet
zelf; ze start wel de use case die de taak vraagt.

## Doel

Een taak uitvoeren of afsluiten, en zo de keten verder zetten.

## Begintoestand

Een open taak.

## Hoofdscenario

1. De toezichthouder opent de taak.
2. Het systeem stelt de use case voor die de taak vraagt (bv. *controle plannen* bij een opvolgtaak,
   *opladen in het VHP* bij een mislukte registratie).
3. De toezichthouder voert die use case uit; de taak krijgt status *gepland* of *afgerond*.
4. Het systeem registreert de datum van afsluiting.

## Alternatieve en uitzonderingsscenario's

- **Taak vervalt** (bv. onterechte klacht): afsluiten met een reden.
- **Herverdelen**: de HHM wijst de taak aan een andere toezichthouder toe.

## Eindtoestanden

Ongewijzigd (de gestarte use case bepaalt de nieuwe toestand).

## Gegevens

Status en datum afgesloten van de taak, reden.

## Regelgeving

Geen.

## VHP

Niet naar het VHP.

## Bron

Userflow *voorbereiding*: "taken ophalen"; thesaurus (status *open / gepland / afgerond*).

## Open vragen

Geen.
