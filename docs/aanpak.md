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

## De grens met het Vlaams Handhavingsplatform

De applicatie geeft vaststellingen en maatregelen/herstel door aan het Vlaams Handhavingsplatform
(VHP). Om later vlot te kunnen integreren zonder het VHP na te bouwen, geldt
([afstemming](analyse/vhp-afstemming.md)):

- **eigen processen** (aanleiding, controle, taak, inspectietype, actiepunt, waarnemingen) modelleren
  we vrij;
- **op de grens** (vastgesteld feit, belanghebbende, locatie, rechtsbrononderdeel, stuk,
  maatregelendossier, publieke schade, hersteldossier) volgen we de termen en codelijsten van het
  VHP, en is elk verplicht veld uit ons model te halen;
- **wat het VHP beheert** (handhavingsbeslissing, sanctiedossier, kennisgeving, recidive) kennen we
  enkel via de identificator van het VHP.

De codelijsten van het VHP worden uit de API-specificatie gegenereerd; elk datavoorbeeld met een
vaststelling of maatregel toont in zijn bespreking hoe de payload voor het VHP gevuld wordt.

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
| Vlaams Handhavingsplatform (API, release R115) | codelijsten en verplichte velden aan de grens: vastgesteld feit, stuk, belanghebbende, maatregelen en herstel |
