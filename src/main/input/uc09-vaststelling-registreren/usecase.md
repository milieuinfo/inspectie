---
begin: [T05, T06, T07, T08, T09, T10, T11]
eind: [T08, T25]
---

# UC09 — Vaststelling registreren

| | |
|---|---|
| Context | beide |
| Primaire actor | toezichthouder (TH1 of TH2) |
| Andere actoren | — |
| Trigger | de toezichthouder stelt iets vast: een schending, een dreigende schending, naleving, of de (niet-)uitvoering van een actiepunt |

Overzicht van de keten: [`analyse/use-cases.md`](../../../../analyse/use-cases.md).

## Doel

Een vaststelling vastleggen met het oordeel van de toezichthouder, de betrokken belanghebbenden, de
rechtsgrond en de bewijsstukken. Vaststellingen met een schending zijn de bron van de vastgestelde
feiten die later naar het VHP gaan.

## Begintoestand

De controle is **open**: T05, T06, T07, T08, T09, T10 of T11. Vaststellingen kunnen geregistreerd
worden **zolang de controle niet afgesloten is**, op het terrein of op kantoor (afspraak 9/12/2026).

## Hoofdscenario

1. De toezichthouder kiest *registreer vaststelling* (vanuit de controle of vanuit een inspectietype).
2. Hij geeft een **omschrijving**.
3. Hij geeft het **oordeel**: naleving, dreigende schending, normschending, inbreuk, misdrijf, of *nog
   te bepalen*.
4. Hij koppelt de **belanghebbende(n)**, elk per feit met precies één VHP-rol en nul of meer
   hoedanigheden. Standaard: de belanghebbenden van de controle, met de rol *vermoedelijke overtreder*
   bij een schending.
5. Hij koppelt de vaststelling optioneel aan het **inspectietype** en de themagegevens waaruit ze volgt.
6. Hij koppelt een **rechtsbrononderdeel** (regelgeving en artikel; bij VLAREM ook de rubriek). Het VHP
   verwacht het artikel met de strafbepaling én het inhoudelijke artikel, waarvan minstens één uit een
   basisdecreet (DABM of VCRO); een bijzondere vergunningsvoorwaarde verwijst naar het artikel dat ze
   afdwingbaar maakt, met de voorwaarde als tekst (beslisdocument, C6 en D5).
   Verplicht bij normschending, inbreuk of misdrijf; optioneel anders. Bij een vaststelling op een
   actiepunt is het rechtsbrononderdeel van de eerdere vaststelling de standaard.
7. Hij koppelt minstens één **locatie** (verplicht; standaard de locatie van de themagegevens, anders
   die van de controle; desnoods *niet gespecificeerd* met alleen de gemeente). Het VHP eist geen
   locatie, maar zonder locatie valt een feit buiten de filter op provincie (UC96) en buiten het
   opzoeken van recidive op locatie (afspraak 11/12/2026).
8. Hij koppelt **stukken** (optioneel): foto's, opnames, documenten, analyseresultaten.
9. Optioneel: **koppel aan een openstaand actiepunt** (de lijst toont de openstaande actiepunten van het
   stamdossier):
   1. **actiepunt afsluiten**: de uitvoering is vastgesteld; datum van afsluiting. Volgt het actiepunt
      uit een beslissing in het VHP, dan levert dit een vervolgstap *attest van uitvoering of
      doorhaling* op (UC26);
   2. **niet uitgevoerd**: het actiepunt blijft open of wordt gesloten met een **opvolgend actiepunt**
      (omschrijving, uitvoeringstermijn); dit kan een vervolgstap *attest van niet-uitvoering* opleveren
      (optioneel, UC26).
10. Hij registreert een taak (optioneel, UC92).

## Alternatieve en uitzonderingsscenario's

- **3a. Oordeel later**: *nog te bepalen* mag, maar het oordeel is verplicht om de controle af te sluiten
  (UC12).
- **6a. Rechtsbrononderdeel later**: mag, maar is verplicht om de controle af te sluiten.
- **4a. Meerdere belanghebbenden** (bv. bij een erkenning: opdrachtgever en uitvoerder, meestal met
  een relatie, soms zonder; bij ketentoezicht de vervoerder, producent en ontvanger van één transport):
  elke vaststelling noemt alleen de belanghebbenden die bij dat feit betrokken zijn; het systeem stelt
  die van de vorige vaststelling voor. Dat is de scheidingslijn voor het pv (UC16): wie niet bij hetzelfde feit
  betrokken is, ontvangt elkaars pv niet.
- **8a. In bewaring nemen** (Kaderdecreet, art. 17): de toezichthouder neemt dieren, voorwerpen,
  dragers van informatie of documenten die voor het bewijs van belang zijn in bewaring, of brengt ze op
  een andere wijze in zekerheid, zo nodig met verzegeling. Hij maakt zo spoedig mogelijk, zo mogelijk
  ter plaatse, een **akte van bewaring** op en bezorgt de houder meteen een afschrift. Hoe de applicatie
  dat registreert: beslisdocument, B16.
- **9a. Een feit dat blijft duren** (bv. exploiteren zonder vergunning, nog steeds bij een opvolgcontrole):
  de vaststelling wordt gekoppeld aan het bestaande vastgesteld feit. Eén vastgesteld feit kan zo
  meerdere vaststellingen op verschillende tijdstippen hebben; ze gaan met een navolgend pv of verslag
  van vaststelling in het bestaande dossier (UC16).
- **9b. Nieuw feit**: alleen als het feit stopte en opnieuw begint, als er een andere vermoedelijke
  overtreder is (bv. na een overname), of als er al een beslissing is over het vorige feit. Een nieuw
  feit komt in een waarschuwing of een aanvankelijk pv of verslag van vaststelling en opent een nieuw handhavingsdossier (beslisdocument, A2).

## Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| **T08 vaststelling geregistreerd** | UC09 (volgende), UC07, UC10 terreinwerk beëindigen, UC12 controle afsluiten |
| **T25 feit afgehandeld** (een actiepunt afgesloten waardoor het laatste open spoor sluit: herstel via het attest (UC26), of sanctie bij regularisatie binnen de termijn van een waarschuwing) | UC26 vervolgstap registreren, UC28 handhavingsdossier afsluiten |

## Gegevens

Vaststelling (omschrijving, oordeel, tijdstip, vastgesteld feit: nieuw of bestaand), belanghebbende met VHP-rol en hoedanigheden, rechtsbrononderdeel
(ELI én Vlaamse Codex document en artikel), locatie (identificator uit het basisregister of
niet-gespecificeerd), stukken, actiepunt (status, datum afsluiting, opvolgend actiepunt).

## Regelgeving

- Kaderdecreet, art. 2 (definities van misdrijf, inbreuk, normschending), art. 9, §1 (vermoeden van een
  misdrijf, inbreuk of normschending), art. 16 (audiovisuele middelen), art. 17 (bewijs verzekeren).
- Kaderdecreet, art. 72: de uitvoering van maatregelen wordt gemeld en door de toezichthouder of
  herstelinstantie gecontroleerd.

## VHP

Nog niet doorgegeven: dat gebeurt bij het opladen van het bestuursdocument (UC22). Wat hier moet
ontstaan, zodat het later kan:

| VHP-veld (`PostVastgesteldFeitDto` e.a.) | Uit deze use case |
|---|---|
| `handhavingsdossierId` | pas bij het opladen: het dossier van het bestuursdocument (UC16, UC22) |
| `vastgesteldFeit.omschrijving` | omschrijving |
| `vastgesteldFeit.soort` | oordeel: misdrijf, inbreuk, normschending; *dreigende schending* en naleving gaan niet als feit naar het VHP (beslisdocument, A1) |
| `vastgesteldFeit.datumVaststelling` | datum van het tijdstip van vaststelling |
| rollen (`/vermoedelijke-overtreders`, `/andere-belanghebbenden`, …) | belanghebbenden met VHP-rol (en hoedanigheden) |
| `PostLocatieDto` | locatie: `objectId` van gebouw, gebouweenheid, perceel (capakey) of adres; of een adres zonder structuur (NIS-code, straat, huisnummer, postcode); of niet gespecificeerd (NIS-code van de gemeente, punt in Lambert 72) (beslisdocument, C2 en C3) |
| `PostRechtsbrononderdeelDto` (`referentieVlaamseCodexDocument`, `…Artikel`) | rechtsbrononderdeel |

## Bron

Userflow *controle registreren*: "registreer vaststellingen → koppel belanghebbenden → koppel aan
actiepunten (optioneel) → actiepunt afsluiten? → opvolgend actiepunt formuleren → koppel
rechtsbrononderdeel → koppel locatie → koppel stukken", met de regels voor oordeel en
rechtsbrononderdeel uit de notities. Vervolgstappen: `analyse/beslisdocument.md`, deel E.

## Open vragen

In het [beslisdocument](../../../../analyse/beslisdocument.md): A1, A2.
