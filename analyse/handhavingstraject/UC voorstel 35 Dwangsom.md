# UC35 — Verbeurde dwangsom opleggen en invorderen

Voorstel voor een eigen use case. Hij hoort bij geen enkele deelstroom alleen: een dwangsom kan
verbeuren bij elke bestuurlijke beslissing met dwangsom. Hij hoort bij de use flow
`Use flow handhavingstraject PV tot afsluiten_To Be.drawio`, tabbladen 2 (beveiliging), 4
(bestuurlijk herstel), 5 (herstelschikking) en 8 (uitvoering opvolgen). Status: **voorstel**, nog
niet opgenomen in `inspectie/analyse/use-cases.md` en `releaseplan.yml`.

| | |
|---|---|
| Context | kantoor |
| Primaire actor | toezichthouder of herstelinstantie die de beslissing nam of bekrachtigde (TH1) |
| Andere actoren | HHM (nalezen, ondertekenen), overtreder (debiteur), financiële dienst (ontvangt de financiële fiche), gerechtsdeurwaarder; RO: Vlaamse herstelraad (advies bij niet-invordering) |
| Trigger | een beslissing met dwangsom is niet (tijdig) uitgevoerd: de uitvoeringstermijn is verstreken (UC24) of een controle toont niet-naleving (UC25, UC02) |

Begin: **T21 termijn verstreken** of **T22 uitvoering gemeld** (onvolledig), bij een beslissing met
dwangsom. Eind: **T14 bestuursdocument opgemaakt** (begeleidende brief, ingebrekestelling of
beslissing tot niet-invordering).

## Doel

De verbeurde dwangsom vaststellen en de overtreder laten betalen: met een **begeleidende brief**
aan de overtreder, een **financiële fiche** voor de financiële dienst en, als niet betaald wordt,
een **ingebrekestelling**, voor het dossier naar de gerechtsdeurwaarder gaat.

## Waar de dwangsom vandaan komt

De dwangsom wordt **opgelegd in een beslissing**, niet in deze use case. Hier wordt hij **verbeurd
verklaard en ingevorderd**.

| Beslissing met dwangsom | Use case waarin hij opgelegd wordt | KVH |
|---|---|---|
| beveiligingsbevel (ook mondeling, ter plaatse) | UC33, UC18 | art. 65 |
| herstelbevel | UC19 | art. 52 |
| herstelschikking (dwangsom bij miskenning van de afspraken) | UC18 | art. 60, 5° |
| aanmaning | geen dwangsom: een aanmaning is geen uitvoerbare titel | art. 49 |

Twee regels bepalen wanneer invorderen kan (art. 70):

- de dwangsom verbeurt pas **na betekening** van de uitvoerbaar gewaarmerkte beslissing (§3);
- de vordering tot betaling **verjaart zes maanden** na het verbeuren (§4).

## Hoofdscenario

1. Het systeem toont de beslissing met dwangsom: bedrag en wijze (per dag, per overtreding of
   forfaitair), maximum, datum van betekening, uitvoeringstermijn en de vaststellingen van
   niet-naleving.
2. Het systeem **berekent** het verbeurde bedrag uit de gegevens van de beslissing en de periode van
   niet-naleving (van het einde van de termijn tot de vaststelling of de uitvoering), begrensd door
   het maximum. De toezichthouder past het aan als hij anders oordeelt (bv. een kortere periode).
3. Hij beslist **invorderen** (standaard) of **niet invorderen** (zie 3a).
4. Het systeem maakt de **begeleidende brief** aan de overtreder, voorgevuld: verwijzing naar de
   uitvoerbaar gewaarmerkte beslissing (de titel), de vastgestelde niet-naleving, het verbeurde
   bedrag met de berekening, de betalingstermijn en de betaalgegevens. De toezichthouder past enkel
   aan wat afwijkt.
5. Het systeem maakt de **financiële fiche** voor de financiële dienst, voorgevuld met de debiteur,
   het bedrag, de titel (beslissing, datum, datum van betekening), het dossiernummer en de
   betaalreferentie. Het is een intern stuk: geen kennisgeving aan de overtreder.
6. De brief volgt de documentketen (UC20–UC23); de fiche gaat naar de financiële dienst. In het VHP
   wordt het een vervolgstap *inning dwangsom* (UC26).
7. Het systeem zet een taak *betaling opvolgen* met de betalingstermijn als einddatum (UC24).
8. **Niet betaald** binnen de termijn: het systeem maakt de **ingebrekestelling**, voorgevuld met
   de gegevens van de brief, een nieuwe betalingstermijn en de vermelding dat daarna de
   gerechtsdeurwaarder wordt ingeschakeld. Ze volgt de documentketen (UC20–UC23), met een
   beveiligde zending.
9. Blijft betaling uit, dan bezorgt het systeem de uitvoerbaar gewaarmerkte beslissing met het
   verschuldigde bedrag aan de **gerechtsdeurwaarder** (UC26, UC23).

## Alternatieve en uitzonderingsscenario's

- **3a. Niet invorderen**: de toezichthouder beslist de dwangsom niet of slechts gedeeltelijk in te
  vorderen (art. 99), met een korte motivering. Voor RO vraagt hij eerst advies aan de Vlaamse
  herstelraad. Het systeem maakt het bestuursdocument *beslissing tot niet-invordering*; geen brief,
  fiche of ingebrekestelling.
- **Verjaring dreigt**: het systeem signaleert vijf maanden na het verbeuren dat de vordering na zes
  maanden verjaart (UC24). Zonder actie geen automatische invordering.
- **Betaald**: de toezichthouder of de financiële dienst registreert de betaling (datum, bedrag); de
  taak *betaling opvolgen* sluit. Gedeeltelijke betaling: het systeem toont het saldo.
- **Dwangsom loopt verder**: is de niet-naleving nog niet voorbij, dan kan de toezichthouder later
  een volgende invordering starten voor de nieuwe periode; het systeem rekent verder vanaf de vorige.
- **Niet individueel geïdentificeerde adressant of derde** (art. 65, §5; art. 71, §2): de beslissing
  is geen titel tegen hem. In plaats van stap 9 maakt de toezichthouder een gemotiveerd
  **dwangbevel** op en waarmerkt het uitvoerbaar (UC26; beslisdocument, C8).
- **Schorsend beroep** (UC30): volgt na het beroep een nieuwe beslissing, dan moet die eerst
  gewaarmerkt en samen met de titel betekend worden voor de dwangsom opnieuw kan verbeuren (art. 70,
  §4; UC26).
- **Meerdere overtreders**: per overtreder een brief, fiche en eventueel ingebrekestelling, met het
  bedrag dat hij verschuldigd is.

## Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| **T14 bestuursdocument opgemaakt** (begeleidende brief, ingebrekestelling of beslissing tot niet-invordering) | UC20 nalezen door de HHM |
| betaald | UC28 (feit afgehandeld als ook de andere sporen gesloten zijn) |
| titel bij de gerechtsdeurwaarder | buiten DBS (invordering door de deurwaarder) |

## Gegevens

Dwangsom (bedrag, wijze, maximum; uit de beslissing), periode van niet-naleving, verbeurd bedrag en
berekening, beslissing invorderen of niet (motivering, advies herstelraad), begeleidende brief,
financiële fiche (debiteur, bedrag, titel, datum van betekening, dossiernummer, betaalreferentie),
betalingstermijn, ingebrekestelling (datum, nieuwe termijn), betaling (datum, bedrag, saldo),
bezorging aan de gerechtsdeurwaarder.

## Regelgeving

KVH art. 52 en 65 (dwangsom bij herstel- en beveiligingsbevel), art. 60, 5° (dwangsom in een
herstelschikking), art. 65, §5 en 71, §2 (dwangbevel), art. 70, §1 (uitvoerbaar waarmerken; de
beslissing is titel voor de inning), §3 (verbeurt pas na betekening), §4 (verjaring na zes maanden;
opnieuw betekenen na een schorsend beroep), art. 99 (niet-invordering; RO: advies Vlaamse
herstelraad).

## Aansluiting bij beslissingen

Beslisdocument A15 (Orafin) is uitgesteld: DBS geeft het bedrag nog niet automatisch door aan het
boekhoudsysteem. De **financiële fiche** is de manuele tussenstap tot die beslissing valt; daarna kan
ze vervangen worden door een koppeling.

## Aanpassingen aan bestaande use cases

| Use case | Aanpassing |
|---|---|
| UC26 | Het scenario *Inning van een verbeurde dwangsom* verwijst naar UC35 voor brief, fiche en ingebrekestelling; de bezorging aan de gerechtsdeurwaarder en het dwangbevel blijven in UC26. |
| UC24 | Bewaken: betalingstermijn van de brief en van de ingebrekestelling, en de verjaring van zes maanden na het verbeuren. |
| UC19, UC33 | Bij niet-naleving van een bevel met dwangsom naar UC35 verwijzen. |
| UC81 | Sjablonen voor begeleidende brief, financiële fiche, ingebrekestelling en beslissing tot niet-invordering. |
| releaseplan | UC35 ten laatste in de release waarin een beslissing met dwangsom voor het eerst kan verbeuren. |

## Open punten

Deze punten horen in `inspectie/analyse/beslisdocument.md`:

1. Welke gegevens vraagt de financiële dienst op de financiële fiche, en in welke vorm (pdf, mail,
   formulier)?
2. Wie registreert de betaling: de toezichthouder of de financiële dienst?
3. Welke betalingstermijnen gelden voor de begeleidende brief en voor de ingebrekestelling, en moet
   de HHM de ingebrekestelling ondertekenen?
4. Blijft de financiële fiche nodig als Orafin gekoppeld wordt (beslisdocument A15)?
5. Valt de invordering van een dwangsom die een **rechter** oplegt (gerechtelijk herstel, tabblad 6)
   ook onder deze use case, of loopt die volledig buiten DBS?
