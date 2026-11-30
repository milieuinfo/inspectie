# inspectie

Analyse van een nieuwe applicatie voor inspectie binnen het beleidsdomein Omgeving (Vlaanderen).

## Aanpak

1. **Datavoorbeelden** van concrete inspectiecasussen als Linked Data (`src/main/input/`),
   gemodelleerd volgens [oslo-ld-kit](https://github.com/milieuinfo/oslo-ld-kit) en gevalideerd met
   [ld-mcp](https://github.com/milieuinfo/ld-mcp).
2. **Ontologie** `inspectie.ttl`, afgeleid uit de voorbeelden, met het applicatieprofiel (SHACL).
3. **Generatie** van databankschema, modelklassen en documentatie met
   [ODDToolkit](https://github.com/milieuinfo/oddtoolkit) (`documentatie/datamodel/`).

Het model hergebruikt SSN/SOSA 2023, PROV-O, P-PLAN, RIEPR (exploitaties en installaties), het AP
Omgevingsvergunning, CPSV-AP, ELI (regelgeving) en de codelijsten van het beleidsdomein (CSOR, VLAREM-rubrieken,
gewestelijke handhavingsprioriteiten).

Publicatie: <https://milieuinfo.github.io/inspectie/>.

## Datavoorbeelden

Nog geen.

## Aan de slag

Zie `CLAUDE.md` §6: Java 21+, `tools/ld-mcp-vocab.jar`, en in Claude Code `/nieuw-voorbeeld`.
