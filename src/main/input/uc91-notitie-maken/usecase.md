# UC91 — Notitie maken

| | |
|---|---|
| Context | beide |
| Primaire actor | toezichthouder |
| Andere actoren | — |
| Trigger | de toezichthouder wil iets onthouden, bv. een nieuwe contactpersoon of een nieuw aangevraagde vergunning |

Overzicht van de keten: [`analyse/use-cases.md`](../../../../analyse/use-cases.md).

**Ondersteunende use case:** start vanuit elke use case en verandert de toestand van de keten niet.

## Doel

Relevante informatie vastleggen bij het stamdossier (of een controle of dossier), op elk moment, zonder
het lopende werk te verliezen.

## Begintoestand

Elke toestand.

## Hoofdscenario

1. De toezichthouder opent *notitie* vanuit het scherm waar hij werkt (bv. het startscherm van de
   controle).
2. Het systeem koppelt de notitie standaard aan het stamdossier van de lopende controle of het lopende
   dossier.
3. De toezichthouder schrijft de notitie en bewaart.
4. Het systeem keert terug naar het scherm waar hij was, met het werk intact.

## Alternatieve en uitzonderingsscenario's

- De notitie kan ook aan een controle, vaststelling of handhavingsdossier hangen.

## Eindtoestanden

Ongewijzigd.

## Gegevens

Notitie (tekst, tijdstip, auteur, waaraan gekoppeld).

## Regelgeving

Geen.

## VHP

Niet naar het VHP. Een notitie bij een vaststelling kan in de tekst van een pv terechtkomen (UC16).

## Bron

Userflow *controle registreren*: "maak notitie met relevante informatie (over stamdossier) vb. nieuw
contactpersoon, vb. nieuwe vergunning aangevraagd. Moet op ieder moment parallel kunnen gebeuren, vb.
vanaf startscherm controle, zonder werk te verliezen".

## Open vragen

Geen.
