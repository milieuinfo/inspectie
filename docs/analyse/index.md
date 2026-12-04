# Analyse

De analyse vertrekt van het materiaal van de business en van de regelgeving. Daaruit volgen de
[begrippen](../begrippen/index.md), en later de use cases, de datavoorbeelden en de ontologie.
Deze pagina's tonen de werkdocumenten zoals ze in de repo staan, met de vragen die nog open zijn.

## Bronnen

| Bron | Wat | Gebruikt voor |
|---|---|---|
| Conceptueel domeinmodel, versie 5 ([bekijken](https://viewer.diagrams.net/?nav=1#Uhttps%3A%2F%2Fraw.githubusercontent.com%2Fmilieuinfo%2Finspectie%2Fmain%2Fanalyse%2Fbronnen%2Fdomeinmodel%2Fdomeinmodel%2520algemeen_versie5OSLO.drawio), [bestand](https://github.com/milieuinfo/inspectie/blob/main/analyse/bronnen/domeinmodel/domeinmodel%20algemeen_versie5OSLO.drawio)) | draw.io-schema van de business-analyse: klassen met attributen en waardelijsten, en notities met open vragen | kandidaat-begrippen en hun samenhang |
| [Regelgeving](regelgeving.md) | het DABM en het Kaderdecreet Vlaamse Handhaving, geconsolideerd, met hun ELI | de definities van de begrippen |
| [Vlaams Handhavingsplatform](vhp.md) | de API-specificatie (OpenAPI) van het VHP, release R115, met de [velden die we doorgeven](vhp-velden.md) | de grens met het VHP: termen, codelijsten en verplichte velden |
| [Documentatie van het VHP](https://vo-ajh.atlassian.net/wiki/spaces/VH) (Confluence) | hoe het VHP werkt: processen, uitleg bij de velden, FAQ | de API juist begrijpen en definities onderbouwen; niet als ontwerp voor onze werkprocessen |

Ontvangen bronmateriaal staat ongewijzigd in
[`analyse/bronnen/`](https://github.com/milieuinfo/inspectie/tree/main/analyse/bronnen); wat
eruit afgeleid wordt, verwijst ernaar als bron.

## Werkdocumenten

- [Voorstel van begrippen](begrippenvoorstel.md): per kandidaat-begrip uit het domeinmodel wat
  het schema zegt, of het al met een definitie in de thesaurus staat, en de vragen aan de
  business.
- [Afstemming met het VHP](vhp-afstemming.md): wat we vrij modelleren, waar we de termen en
  codelijsten van het Vlaams Handhavingsplatform volgen, en wat we enkel bij naam (identificator)
  kennen; met de verschillen die de business moet beslissen.
