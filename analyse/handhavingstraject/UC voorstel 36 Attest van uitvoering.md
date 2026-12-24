# UC36 — Uitvoering beoordelen en attest van uitvoering opmaken

Voorstel voor een eigen use case. Hij hoort bij geen enkele deelstroom alleen: na elke beslissing
met actiepunten moet de uitvoering beoordeeld en meegedeeld worden. Hij hoort bij de use flow
`Use flow handhavingstraject PV tot afsluiten_To Be.drawio`, tabbladen 3 (aanmaning), 4
(bestuurlijk herstel), 5 (herstelschikking), 6 (gerechtelijk herstel) en 8 (uitvoering opvolgen).
Status: **voorstel**, nog niet opgenomen in `inspectie/analyse/use-cases.md` en `releaseplan.yml`.

| | |
|---|---|
| Context | kantoor (de controle zelf gebeurt eventueel op het terrein, UC05) |
| Primaire actor | toezichthouder als herstelinstantie (TH1) |
| Andere actoren | HHM (nalezen, ondertekenen), melder (meestal de overtreder), andere herstelplichtigen; RO: gemeente en parket (praktijk) |
| Trigger | de overtreder meldt de uitvoering (UC25), of de termijn is verstreken en de toezichthouder controleert (UC24, UC02) |

Begin: **T22 uitvoering gemeld** of **T21 termijn verstreken**, bij een beslissing met actiepunten
(aanmaning, herstelbevel, herstelschikking, vonnis). Eind: **T14 bestuursdocument opgemaakt** (attest
van uitvoering of mededeling van het resultaat).

## Doel

Op basis van de melding of een controle oordelen of de maatregelen uitgevoerd zijn, en dat
meedelen: met een **attest van uitvoering** als alles uitgevoerd is, of met een **mededeling van het
resultaat** als dat niet zo is. Het attest is het enige bewijs van herstel en van de datum ervan
(art. 72).

## Hoofdscenario

1. Het systeem toont de beslissing, de actiepunten met hun termijn en status, de melding van
   uitvoering met de bewijsstukken (UC25) en de vaststellingen van een eventuele controle (UC09).
2. De toezichthouder **oordeelt**: volledig uitgevoerd, of niet (volledig) uitgevoerd. Hij kan dat
   doen op basis van de bewijsstukken alleen, of na een controle (UC05, administratief of ter
   plaatse). Het systeem schrijft geen controle voor.
3. **Volledig uitgevoerd**: het systeem maakt het **attest van uitvoering**, voorgevuld met de
   beslissing, de uitgevoerde maatregelen en de **datum van uitvoering** (standaard de datum uit de
   melding of de vaststelling). De toezichthouder past alleen aan wat afwijkt.
4. Het systeem stelt de **ontvangers** voor: de melder en de andere herstelplichtigen (art. 72). Voor
   RO ook de gemeente, en het parket als het dossier daar nog loopt (praktijk, V7). De toezichthouder
   kan ontvangers schrappen of toevoegen.
5. Het attest volgt de documentketen (UC20–UC23). Het systeem registreert het in het VHP als
   vervolgstap *attest van uitvoering of doorhaling* bij de laatste beslissing (UC26); daarmee staat
   het in het maatregelenregister (art. 82, 4°, i) en is het spoor **herstel** van het feit gesloten.
6. De actiepunten krijgen de status *uitgevoerd*; de taken voor opvolging sluiten.

## Alternatieve en uitzonderingsscenario's

- **2a. Niet (volledig) uitgevoerd**: er bestaat geen "attest van niet-uitvoering" in het KVH (V6).
  Het systeem maakt een **mededeling van het resultaat van de controle** aan de melder (art. 72),
  voorgevuld met wat wel en niet uitgevoerd is. In het VHP kan optioneel de vervolgstap *attest van
  niet-uitvoering* (UC26). Daarna kiest de toezichthouder een vervolg:
  - een nieuwe termijn bij schriftelijke overeenkomst (UC26, *overeenkomst verlenging termijn*);
  - bestuurlijk herstel, herstelschikking of gerechtelijk herstel (UC18, tabbladen 4–6);
  - bij een bevel met dwangsom: de dwangsom invorderen (UC35).
- **2b. Termijn verstreken zonder melding**: het systeem signaleert het (UC24). De toezichthouder
  controleert of kiest meteen een vervolg; zonder actie gebeurt er niets automatisch.
- **2c. Gedeeltelijk uitgevoerd bij een gesplitste aanmaning** (UC18-A, 2b): een attest voor de
  aanmaning die volledig uitgevoerd is, een mededeling van het resultaat voor de andere.
- **3a. Attest van doorhaling** (art. 85, §3): werd de beslissing of de dagvaarding overgeschreven op
  het hypotheekkantoor, dan geldt het attest als attest van doorhaling. Het systeem vermeldt het en
  maakt een taak om de kantmelding te laten inschrijven (of het attest in het maatregelenregister
  op te nemen, art. 85, §5).
- **3b. Financieel equivalent betaald**: het attest vermeldt de betaling in plaats van het feitelijk
  herstel.
- **RO, na het attest**: onderhoudswerken aan het voorwerp van de herstelmaatregel mogen; het
  systeem neemt dat standaard op in de tekst (VCRO titel VI, hfdst. III).

## Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| **T14 bestuursdocument opgemaakt** (attest van uitvoering) | UC20–UC23, daarna UC26 (vervolgstap) en UC28 (afsluiten als ook het spoor sanctie gesloten is) |
| **T14 bestuursdocument opgemaakt** (mededeling van het resultaat) | UC20–UC23, daarna UC18, UC26 of UC35 |

## Gegevens

Oordeel (volledig of niet, datum), datum van uitvoering, uitgevoerde en niet-uitgevoerde
maatregelen, attest van uitvoering of mededeling van het resultaat, ontvangers, attest van
doorhaling (ja/nee, kantmelding), status van de actiepunten.

## Regelgeving

KVH art. 48 (financieel equivalent), art. 72 (melding, controle, mededeling van het resultaat,
attest van uitvoering als enig bewijs), art. 82, 4°, i (attest in het maatregelenregister), art. 85,
§3 en §5 (attest van doorhaling, opname in het maatregelenregister); VCRO titel VI, hfdst. III
(onderhoudswerken na het attest).

## VHP

`PostVervolgstapDto` met soort *attest van uitvoering of doorhaling* (verplicht) of *attest van
niet-uitvoering* (optioneel), met het stuk (UC26).

## Aanpassingen aan bestaande use cases

| Use case | Aanpassing |
|---|---|
| UC09 | *Actiepunt afsluiten* en *niet uitgevoerd* leiden naar UC36 voor het attest of de mededeling, in plaats van rechtstreeks naar UC26. |
| UC26 | Het stuk bij de vervolgstap *attest van uitvoering* komt uit UC36. |
| UC81 | Sjablonen voor het attest van uitvoering en de mededeling van het resultaat. |
| releaseplan | UC36 in dezelfde release als de eerste beslissing met actiepunten (UC18, soort aanmaning). |

## Open punten

Deze punten horen in `inspectie/analyse/beslisdocument.md`:

1. Moet de HHM het attest van uitvoering en de mededeling van het resultaat nalezen en
   ondertekenen, of volstaat de toezichthouder?
2. Blijft het attest voor RO ook naar de gemeente en het parket gaan? (V7)
3. Geeft DBS de optionele vervolgstap *attest van niet-uitvoering* door aan het VHP, nu het KVH dat
   attest niet kent? (V6)