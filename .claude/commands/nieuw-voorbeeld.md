---
description: Nieuw datavoorbeeld voor inspectie aanmaken
allowed-tools: Skill, mcp__ld-vocab__lookup_term, mcp__ld-vocab__search_terms, mcp__ld-vocab__validate_file
---

# Nieuw datavoorbeeld voor inspectie aanmaken

Volg de skill **`new-example`** (`.claude/skills/new-example/SKILL.md`, uit de kit in
`oslo-ld-kit/`). Gaat het om ontvangen brondata (export, formulier, databank), volg dan
`map-source-data`; bij een herziening of een alternatief `revise-mapping` respectievelijk
`alternative-mapping`.

Gebruik het **projectprofiel** uit `CLAUDE.md` §2 en de bestandsset uit §4:

- Map: `src/main/input/<casus>/`; voor een alternatief `src/main/input/<bestaande-casus>/alternatief/`.
- Alle documenten in het **Nederlands**: `README.md`, `bespreking.md` (Nederlandse sectietitels,
  `## 1. Wat stelt dit voorbeeld voor?` …), `opdracht.md`.
- Stel de vragen van stap 1 in het Nederlands.
- Bronbestanden in `source/`, Turtle als `source/<naam>.trig`.
- Tijdzone zonder bronvermelding: `Europe/Brussels` (R12).
- Eenhedenregister: CSOR (`csor-eenheid:`).
- Hergebruik eerst bestaande termen (RIEPR, omgevingsvergunning, CPSV-AP, SSN/SOSA, PROV-O, P-PLAN);
  een nieuwe term in `insp:` wordt genoteerd als kandidaat voor de ontologie (CLAUDE.md §5).
- Valideren met `mcp__ld-vocab__validate_file`.

Schrijf het eindrapport in het Nederlands.
