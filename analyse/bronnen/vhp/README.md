# Vlaams Handhavingsplatform (VHP): API-specificatie

De inspectie-applicatie moet vaststellingen en maatregelen/herstel doorgeven aan het Vlaams
Handhavingsplatform (VHP), beheerd door het Agentschap Justitie en Handhaving. Het VHP steunt op
het Kaderdecreet Vlaamse Handhaving van 14 juli 2023 (art. 4 en 77–83), dezelfde bron als de
definities in de thesaurus. Er is geen OSLO-standaard voor handhaving; deze OpenAPI-specificatie is
de enige formele beschrijving van wat het VHP verwacht.

Wat we doorgeven, moet in deze specificatie passen. De werkprocessen van de applicatie zijn wel de
onze: de processen die het VHP op Confluence beschrijft, nemen we niet zomaar over (zie
[`vhp-afstemming.md`](../../vhp-afstemming.md)).

| Bestand | Module | Waarvoor in dit project |
|---|---|---|
| `dossier-module.yaml` | Dossier module | **de grens**: handhavingsdossier, vastgesteld feit, belanghebbende, locatie, rechtsbrononderdeel, stuk, maatregelendossier, publieke schade, hersteldossier |
| `notificatie-module.yaml` | Notificatie module | wat het VHP ons meldt (stuk toegevoegd, overdracht, verweer, …) |
| `recidive-module.yaml` | Recidive module | eerdere vastgestelde en vervolgde feiten opzoeken |
| `kennisgeving-module.yaml` | Kennisgeving module | ontvangstbewijzen van kennisgevingen |
| `e-dossier-module.yaml` | eDossier module | eDossiers per aansluiter |
| `docubox-module.yaml` | Docubox module | berichten in het e-loket en Mijn Burgerprofiel (niet voor ons) |
| `application-status.yaml` | Applicatie status | bereikbaarheid |

**Herkomst.** Release **R115**, opgehaald op 1/12/2026 van de testomgeving:
<https://handhaving.api.test-vlaanderen.be/docs/swagger-ui/index.html> (de lijst van modules staat
in `/docs/swagger-config`). De specificatie is publiek en bevat geen persoonsgegevens.

**Afgeleid** door [`scripts/vhp_codelijsten.py`](scripts/vhp_codelijsten.py), reproduceerbaar:

- de codelijsten (SKOS) in
  [`vhp.ttl`](../../../src/main/resources/be/vlaanderen/omgeving/data/id/conceptscheme/vhp/vhp.ttl),
  geladen door `ld-vocab`, zodat datavoorbeelden met `dct:type` naar een VHP-waarde verwijzen;
- de lijst van [velden die we doorgeven](velden.md), met wat verplicht is.

De afstemming met de thesaurus staat in [`vhp-afstemming.md`](../../vhp-afstemming.md).

**Vernieuwen** bij een nieuwe release (vervang de bestanden, niet ernaast):

```bash
for m in application-status docubox-module dossier-module kennisgeving-module \
         notificatie-module recidive-module e-dossier-module; do
  curl -sS -o analyse/bronnen/vhp/$m.yaml https://handhaving.api.test-vlaanderen.be/docs/$m.yaml
done
.venv/bin/python analyse/bronnen/vhp/scripts/vhp_codelijsten.py
git diff --stat   # nieuwe of verdwenen waarden in vhp.ttl en velden.md nakijken
```

Vermeld de release in de commitboodschap. Een enum die verdwijnt, laat het script falen; een
waarde die verdwijnt, verdwijnt uit `vhp.ttl`: zoek dan de datavoorbeelden die ernaar verwijzen.
