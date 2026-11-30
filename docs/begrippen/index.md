# Begrippen

De thesaurus bevat de domeinterminologie uit de business-analyse: welke term de business gebruikt,
wat hij betekent en waar hij vandaan komt. Hij is het vertrekpunt van de analyse.

Het modelleren gebeurt in twee stappen. Eerst worden de datavoorbeelden uitgedrukt met de geladen,
abstracte modellen (SSN/SOSA, PROV-O, P-PLAN, RIEPR, AP Omgevingsvergunning, CPSV-AP, …). Daarna
krijgt elk begrip uit de thesaurus zijn plaats in dat model: als eigen subklasse wanneer het
eigen regels heeft, anders als begrip in een codelijst dat een algemene klasse typeert
([R18](https://github.com/milieuinfo/oslo-ld-kit/blob/main/guide/linked-data.md#r18--type-with-a-concept-or-with-a-class)).
De thesaurus zelf blijft businesstaal: modelkeuzes staan er niet in.

De thesaurus is een SKOS-conceptschema. Per begrip: een voorkeursterm, synoniemen, een definitie,
de afbakening, een voorbeeld, bredere, engere en verwante begrippen, en de bron.

## Bronnen van de definities

Een definitie wordt nooit verzonnen: ze komt uit de regelgeving of uit het materiaal van de
business. Elk begrip vermeldt zijn bron op twee manieren:

| Eigenschap | Waarde | Voorbeeld |
|---|---|---|
| `dc:source` (DC Elements 1.1) | de bron als tekst, met het artikel | *Kaderdecreet Vlaamse Handhaving van 14 juli 2023, art. 2, 30°* |
| `dct:source` (DCTERMS) | de bron als IRI, waar er een is: voor regelgeving de [ELI](https://eur-lex.europa.eu/eli-register/about.html) van het decreet in Justel | <https://www.ejustice.just.fgov.be/eli/decreet/2023/07/14/2023044829/justel> |

Justel heeft geen ankers per artikel; het artikel staat daarom in de tekst. De gebruikte
regelgeving staat onder [Analyse › Regelgeving](../analyse/regelgeving.md), de kandidaat-begrippen
die nog een definitie nodig hebben onder [Analyse › Voorstel van begrippen](../analyse/begrippenvoorstel.md).

## Begrippen
