# Aanpak

Het project verloopt in drie fasen, in deze volgorde. Een fase begint pas als de vorige haar vragen
beantwoordt.

```mermaid
flowchart LR
    A["1. Datavoorbeelden<br/>casussen als Linked Data"] --> B["2. Ontologie<br/>inspectie.ttl"]
    B --> C["3. Generatie<br/>SQL, Java, TypeScript,<br/>SHACL, diagrammen"]
    style A fill:#60c4e4,stroke:#2E5C8A,color:#000
    style B fill:#7f59ae,stroke:#2E5C8A,color:#fff
    style C fill:#f8b622,stroke:#2E5C8A,color:#000
```

## 1. Datavoorbeelden

Concrete inspectiecasussen worden als Linked Data gemodelleerd volgens de modelleergids
[oslo-ld-kit](https://github.com/milieuinfo/oslo-ld-kit) en gevalideerd met
[ld-mcp](https://github.com/milieuinfo/ld-mcp). Elk voorbeeld heeft een Turtle-bestand, een
Mermaid-diagram, een README en een bespreking in negen vragen. De bespreking vermeldt welke nieuwe
termen het voorbeeld nodig had en waarom geen bestaande term volstond: die lijst is de invoer voor
de ontologie. Keuzes die een werkgroep of de business moet maken, gaan naar een beslisdocument.

## 2. Ontologie

Uit de voorbeelden wordt de domeinontologie `inspectie.ttl` afgeleid. Ze is tegelijk de bron van
het applicatieprofiel: de SHACL-shapes worden gegenereerd uit de OWL-restricties, niet met de hand
bijgehouden.

## 3. Generatie

Uit de ontologie genereert [ODDToolkit](https://github.com/milieuinfo/oddtoolkit) het
databankschema (SQL), Java- en TypeScript-klassen, SHACL en diagrammen.

## Hergebruikte modellen

| Model | Waarvoor |
|---|---|
| SSN/SOSA 2023, PROV-O, P-PLAN | waarnemingen, activiteiten, herkomst en plannen |
| QUDT, OWL-Time, GeoSPARQL | grootheden en eenheden, tijd, plaats |
| RIEPR | exploitant, exploitatie, installatie, emissiepunt |
| AP Omgevingsvergunning | vergunningen en hun voorwaarden |
| CPSV-AP | publieke dienstverlening |
| CSOR | parameters en eenheden van het beleidsdomein |
| VLAREM-rubrieken | ingedeelde inrichtingen en activiteiten |
| Gewestelijke handhavingsprioriteiten | prioriteiten van het handhavingsbeleid |
