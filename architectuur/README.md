# Architectuur van DBS

Werkmap van het ontwikkelteam voor de applicatiearchitectuur van DBS, de inspectie-applicatie van het
departement Omgeving. De analyse (use cases, beslisdocument, thesaurus) staat in [`../analyse/`](../analyse/)
en is van de functioneel analisten; deze map is van het ontwikkelteam.

**Einddoel:** een architectuurplaat van DBS en de modellen die haar onderbouwen, beslist door het team
in een reeks workshops.

**Niet publiek.** Deze map hoort niet bij wat uit de analyse gepubliceerd wordt. Secrets en
Vault-waarden komen hier nooit in, ook niet als de repo privaat is.

## Structuur

| Pad | Inhoud |
|---|---|
| [`platform.md`](platform.md) | Wat vastligt: het platform, de gedeelde bibliotheken, de afspraken voor een nieuwe app |
| [`onderzoek/`](onderzoek/) | Onderzoeksnota's die een workshop voorbereiden (eerste: [datalake, codelijsten en bronnen](onderzoek/datalake-codelijsten-bronnen.md)) |
| [`workshops/NN-…/`](workshops/) | Per workshop `voorbereiding.md` (pre-read), `verslag.md` (beslist / open / actie, parkeerlijst) en `addenda/` (uitgewerkte alternatieven) |
| [`adr/`](adr/) | Architectuurbeslissingen, één bestand per beslissing ([sjabloon](adr/0000-sjabloon.md)) |
| [`diagrammen/`](diagrammen/) | C4-niveau 1–3, deployment-view, toestandsdiagram, sequentiediagrammen (Mermaid) |
| [`plaat/`](plaat/) | De overzichtsplaat voor stakeholders (drawio), afgeleid van C4-niveau 1 en 2 |

## Workshopreeks

| # | Workshop | Doel | Resultaat |
|---|---|---|---|
| 1 | [Drivers en vertrekpunt](workshops/01-drivers-en-vertrekpunt/voorbereiding.md) | Waaraan moet de architectuur voldoen, en wat nemen we over uit bbp en ARMOS? | utility tree, lijst van geopende punten, verzamel-ADR |
| 2 | Context en integraties | DBS tegenover de buitenwereld: wie praat met wie, hoe, en wat als het misloopt | C4-niveau 1, sequentiediagrammen, ADR's per koppeling |
| 3 | Containers en bouwstenen | Waaruit DBS bestaat en met welke technologie | C4-niveau 2, deployment-view, ADR's |
| 4 | Binnenkant van de applicatie | Modules uit het domeinmodel, toestandsmachine, hoe het model in de code komt | C4-niveau 3, toestandsdiagram, ADR's |
| 5 | Transversaal en test | Rollen, logging van raadplegingen, ondertekenen, termijnen, teststrategie | ADR's, testplan |

Workshop 4 heeft het domeinmodel nodig. Is het niet op tijd klaar, dan wisselen workshop 4 en 5.
Vóór workshop 2: de [onderzoeksnota](onderzoek/datalake-codelijsten-bronnen.md) en het antwoord van
de business op beslisdocument A4.

## Werkwijze

**Per workshop**

| Moment | Wat | Wie |
|---|---|---|
| T–5 werkdagen | Pre-read opmaken: per beslispunt de vraag, de aanbeveling (open), haar aannames, wat haar zou omkeren, het zwakste punt, en de alternatieven met hun gevolgen | Claude |
| T–3 | Pre-read controleren: klopt het, is de agenda haalbaar (4–6 punten van ±15–20 minuten)? | tech lead |
| T–2 | Pre-read naar het team | tech lead |
| T0 | De workshop (±2 uur) | team |
| T+1 | ADR's en verslag afwerken; consistentiecheck tegenover de use cases, het releaseplan en eerdere ADR's | Claude |
| T+2 | PR met de ADR's, gereviewd door de tech lead en minstens één ander teamlid. **Een gemergede PR is een bekrachtigde beslissing.** | team |

**In de workshop**

- Geen vaste rollen. De tech lead faciliteert en bedient het gedeelde scherm (Claude Code in deze repo).
- Per beslispunt: (1) vraag en aanbeveling tonen, (2) ronde: akkoord of challenge, (3) discussie over
  de challenges, (4) beslissen, met een live ADR-ontwerp. Punten waar iedereen akkoord gaat, zijn in
  een paar minuten rond.
- Zonder consensus beslist de tech lead, of het punt gaat met een actie (wie, wat, tegen wanneer)
  naar een volgende workshop.
- Vragen aan Claude, altijd via de bediener:

  | Soort | Voorbeeld | Hoe |
  |---|---|---|
  | feit | "Welke use cases schrijven naar het VHP?" | meteen, minder dan een minuut |
  | snelle verkenning | "Wat als we Postgres full-text nemen in plaats van Elasticsearch?" | live, maximaal 5 minuten, naast de opties uit de pre-read |
  | diepere uitwerking | "Werk een offline-first opzet uit en vergelijk ze met de aanbeveling" | op de parkeerlijst, als achtergrondopdracht; resultaat op het einde van de sessie of als addendum bij de volgende pre-read |

- Een alternatief krijgt hetzelfde formaat als de aanbeveling (opties, gevolgen, impact op use cases en
  releaseplan), zodat het vergelijkbaar blijft.
- Elke sessie eindigt met de lijst beslist / open / actie.

## Wisselwerking met de analyse

De use cases en de analyse veranderen nog. De architectuur volgt de analyse, niet omgekeerd; maar
een wijziging aan de ene kant moet het gesprek met de andere kant uitlokken.

- **Elke ADR zegt wat ze raakt**, in het blok `raakt` bovenaan ([sjabloon](adr/0000-sjabloon.md)):
  use cases (UCnn), toestanden (Tnn), voorzieningen (Vnn) en punten uit het beslisdocument.
- **FA → team.** Wie een use case, `analyse/use-cases.md`, het releaseplan of het beslisdocument
  wijzigt, krijgt een melding met de ADR's die het raakt en hun aannames.
- **Team → FA.** Wie een ADR wijzigt, krijgt een melding met de use cases, toestanden, voorzieningen
  en punten die ze raakt.
- **Waar de melding verschijnt:** na elke bewerking in Claude Code (hook in `.claude/settings.json`) en
  bij elke commit (`.githooks/pre-commit`). Ze waarschuwt alleen; ze houdt niets tegen.
- **Wat je dan doet:** vermeld het raakvlak in de beschrijving van de PR (bv. "raakt ADR 0005") en
  vraag iemand van de andere kant om mee te lezen. Klopt een aanname van een ADR niet meer, dan krijgt
  ze de status *te herzien* en komt ze op de agenda van de volgende workshop, of wordt ze via een PR
  herzien. Maakt een ADR een use case onmogelijk of anders, dan wordt dat een vraag aan de FA's in
  het beslisdocument, geen stille afwijking.
- **Controle bij elke terugblik** (begin van een workshop):
  `python3 architectuur/scripts/raakvlakken.py --controle` meldt ADR's die verwijzen naar een use case,
  toestand, voorziening of punt dat hernummerd, gesplitst of geschrapt is;
  `--overzicht` toont per item uit de analyse welke ADR's eraan hangen.

## Afronding

De architectuurplaat, een slotreview van ±1 uur met het hele team, en de overdracht van
de ADR's, een `GLOSSARY.md` (uit de thesaurus) en een `AGENTS.md` naar de repo van de applicatie, zodat
ook de coding agents binnen de gemaakte keuzes werken.

## Stand

| Stuk | Stand |
|---|---|
| [`platform.md`](platform.md) | eerste versie; enkele feiten *te bevestigen* door het platformteam |
| [Onderzoeksnota datalake, codelijsten en bronnen](onderzoek/datalake-codelijsten-bronnen.md) | eerste versie, aan te vullen vóór workshop 2 |
| [C4-context](diagrammen/c4-context.md) | ontwerp voor workshop 2 |
| [Pre-read workshop 1](workshops/01-drivers-en-vertrekpunt/voorbereiding.md) | ontwerp, te controleren door de tech lead |
