# Aanpak

De analyse vertrekt van een thesaurus van de domeinterminologie en verloopt daarna in drie fasen, in
deze volgorde. Een fase begint pas als de vorige haar vragen beantwoordt.

```mermaid
flowchart LR
    T["Thesaurus<br/>businesstaal"] --> A["1. Datavoorbeelden<br/>casussen als Linked Data"]
    A --> B["2. Ontologie<br/>inspectie.ttl"]
    B --> C["3. Generatie<br/>SQL, Java, TypeScript,<br/>SHACL, diagrammen"]
    T -. "plaats van elk begrip" .-> B
    style T fill:#fe7130,stroke:#2E5C8A,color:#000
    style A fill:#60c4e4,stroke:#2E5C8A,color:#000
    style B fill:#7f59ae,stroke:#2E5C8A,color:#fff
    style C fill:#f8b622,stroke:#2E5C8A,color:#000
```

## Thesaurus

De [begrippen](begrippen/index.md) uit de business-analyse, in businesstaal: voorkeursterm,
synoniemen, definitie, afbakening en bron. Er staan nog geen modelkeuzes in.

Het modelleren gebeurt daarna in twee stappen: eerst met de geladen, abstracte modellen, daarna
ingevuld met de businesstaal. Elk begrip krijgt dan een plaats in het model, als eigen subklasse of
als begrip in een codelijst
([R18](https://github.com/milieuinfo/oslo-ld-kit/blob/main/guide/linked-data.md#r18--type-with-a-concept-or-with-a-class)).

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
| OSLO Dossier | zaak, dossier, stuk, procedurestap, activiteitcontext |
| CPSV-AP | publieke dienstverlening |
| ELI | regelgeving: decreten, besluiten en hun artikels als bron en rechtsgrond |
| CSOR | parameters en eenheden van het beleidsdomein |
| VLAREM-rubrieken | ingedeelde inrichtingen en activiteiten |
| Gewestelijke handhavingsprioriteiten | prioriteiten van het handhavingsbeleid |
