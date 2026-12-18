---
# Wat deze beslissing raakt in de analyse: use cases (UCnn), toestanden (Tnn), voorzieningen uit
# het releaseplan (Vnn) en punten uit analyse/beslisdocument.md (A4, B14, …). Wijzigt een FA er een
# van, dan meldt architectuur/scripts/raakvlakken.py deze ADR; wijzigt het team deze ADR, dan meldt
# het script deze use cases, toestanden, voorzieningen en punten. Lege lijst: [].
raakt:
  use_cases: []
  toestanden: []
  voorzieningen: []
  beslisdocument: []
---

# NNNN. <Titel: de beslissing in een paar woorden>

- **Status:** voorgesteld | aanvaard | te herzien | vervangen door [NNNN](NNNN-....md) | verworpen
- **Datum:** dd/mm/jjjj
- **Workshop:** NN, beslispunt WN-n
- **Beslist door:** het team (of: de tech lead, zonder consensus)
- **Afwijking van het strawman:** nee | ja: <hoe>

## Context

Waarom deze beslissing nodig is: de vraag, de betrokken use cases, voorzieningen (Vnn) en
kwaliteitsattributen (Kn uit de utility tree).

## Opties

1. **<Optie A>**: korte beschrijving.
2. **<Optie B>**: korte beschrijving.

## Beslissing

We kiezen **<optie>**, omdat <reden, in termen van de kwaliteitsattributen>.

## Gevolgen

- Positief: …
- Negatief, en wat we eraan doen: …
- Voor de use cases en het releaseplan: …

## Aannames

Wat waar moet zijn opdat deze beslissing goed blijft. Als een aanname wegvalt, komt de beslissing
opnieuw op tafel. Verwijs naar de use cases, toestanden, voorzieningen en punten uit het blok
`raakt` bovenaan: een FA die er een wijzigt, krijgt deze aannames te zien.

## Verworpen opties

Per optie in een zin waarom niet.
