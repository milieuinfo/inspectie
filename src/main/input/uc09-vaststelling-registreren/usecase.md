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
| Trigger | de toezichthouder stelt iets vast: een schending, een dreigende schending, geen schending, of de (niet-)uitvoering van een actiepunt |

Overzicht van de keten: [`analyse/use-cases.md`](../../../../analyse/use-cases.md).

## Doel

Een vaststelling vastleggen met het oordeel van de toezichthouder, de waarnemingen en stukken waarop
ze steunt, en, bij een schending, het vastgesteld feit met de rechtsgrond en de betrokken
belanghebbenden. Vastgestelde feiten gaan later naar het VHP.

Drie lagen (beslisdocument, A19):

| Laag | Inhoud | Leeft |
|---|---|---|
| **waarneming** (UC07) | wat de toezichthouder ziet, telt of meet over een object | één controle |
| **vaststelling** (deze use case) | tijdstip, toezichthouder, controle, omschrijving, 0..n waarnemingen, belanghebbenden met hoedanigheid, stukken, locatie, oordeel; bij een dreigende schending optioneel een rechtsbrononderdeel | één controle |
| **vastgesteld feit** | soort, rechtsbrononderdeel, vermoedelijke overtreder(s) en andere belanghebbenden met VHP-rol, handhavingsdossier | zolang het feit duurt (A2) |

De **oordelen**: *controle geen schending*, *dreigende schending*, *inbreuk*, *misdrijf*,
*normschending*. Alleen de laatste drie maken een vastgesteld feit, met het oordeel als soort.

## Begintoestand

De controle is **open**: T05, T06, T07, T08, T09, T10 of T11. Vaststellingen kunnen geregistreerd
worden **zolang de controle niet afgesloten is**, op het terrein of op kantoor (afspraak 9/12/2026).

## Hoofdscenario

1. De toezichthouder start de vaststelling op een van twee manieren:
   - **vanuit een gegeven** (UC07, 4a): hij selecteert een of meer themaspecifieke gegevens of metingen
     en kiest *vaststelling*. De waarnemingen zijn gekoppeld; object, locatie, belanghebbenden met
     hoedanigheid, inspectietype, stukken (de media bij die gegevens) en het rechtsbrononderdeel dat
     het formulier voorstelt (UC82) zijn voorgevuld;
   - **los vanuit de controle**: hij kiest *nieuwe vaststelling*; ze start leeg en hij duidt zelf de
     waarnemingen aan waarop ze steunt (nul of meer, bv. geen bij *exploiteert zonder vergunning*).
2. Hij geeft een **omschrijving** van wat hij vaststelde.
3. Hij koppelt (optioneel, bij elk oordeel) de **belanghebbende(n)** aan de vaststelling, elk met nul
   of meer **hoedanigheden** (exploitant, eigenaar, opdrachtgever, …), zonder VHP-rol: die bestaat
   alleen op het feit. Standaard: de belanghebbenden en hoedanigheden van de gekoppelde waarnemingen
   (UC07, stap 4.3); zonder waarnemingen die van de controle.
4. Hij geeft het **oordeel**: *controle geen schending*, *dreigende schending*, *inbreuk*, *misdrijf* of
   *normschending*. Het oordeel mag nog leeg blijven (4a). *Controle geen schending* wordt alleen
   expliciet geregistreerd: een gegeven zonder vaststelling betekent *geen oordeel*, niet *in orde*.
5. Bij **inbreuk, misdrijf of normschending** hangt de vaststelling aan een **vastgesteld feit**:
   1. het systeem stelt een open feit voor in het stamdossier met hetzelfde object, en met hetzelfde
      rechtsbrononderdeel zodra dat bekend is (vanuit een gegeven meteen, anders na stap 6); de
      toezichthouder bevestigt met één klik (5a), of kiest *nieuw feit* met een reden uit A2 (5b). Is
      er geen kandidaat, dan maakt het systeem meteen een nieuw feit;
   2. bij een nieuw feit stelt het systeem ook een eerdere vaststelling met *dreigende schending* voor
      (zelfde object, en zelfde rechtsbrononderdeel als dat er is); het nieuwe feit verwijst ernaar
      (5c);
   3. bij een **nieuw feit** neemt het feit het oordeel over als soort, en vult het systeem de
      **belanghebbenden van het feit** voor met die van de vaststelling, met de rol *vermoedelijke
      overtreder*. De toezichthouder past ze aan: elk met precies één VHP-rol en nul of meer
      hoedanigheden;
   4. bij een **bestaand feit** blijft de lijst van belanghebbenden van het feit. Wijkt de vaststelling
      af, dan signaleert het systeem dat (5d).
6. Hij bevestigt of past het **rechtsbrononderdeel** aan (regelgeving en artikel; bij VLAREM ook de
   rubriek): bij een feit op het feit (verplicht; bij een bestaand feit al ingevuld), bij een dreigende
   schending optioneel op de vaststelling. Vanuit een gegeven is de suggestie uit het formulier
   voorgevuld, en hij kan ze aanpassen of aanvullen. Het VHP verwacht het artikel met de strafbepaling
   én het inhoudelijke artikel, waarvan minstens één uit een basisdecreet (DABM of VCRO); een
   bijzondere vergunningsvoorwaarde verwijst naar het artikel dat ze afdwingbaar maakt, met de
   voorwaarde als tekst (beslisdocument, C6 en D5). Bij een vaststelling op een actiepunt is het
   rechtsbrononderdeel van het feit (of van de eerdere vaststelling) waaruit het actiepunt volgt de
   standaard.
   Bij een feit over een GPBV-installatie of een Seveso-inrichting duidt hij aan of het een **ernstige
   schending** van de milieuvoorwaarden is (Seveso: een *belangrijk geval van niet-naleving*). Dat is
   een kenmerk van het feit, geen oordeel; UC24 maakt er een opvolgtaak uit voor een bezoek binnen zes
   maanden (Omgevingshandhavingsbesluit, bijlage 5, art. 4; Seveso-samenwerkingsakkoord, art. 33, §8;
   beslisdocument A11).
7. Hij koppelt minstens één **locatie** (verplicht; standaard de locatie van het object, anders die van
   de controle; desnoods *niet gespecificeerd* met alleen de gemeente). Het VHP eist geen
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

- **3a. Meerdere belanghebbenden** (bv. bij een erkenning: opdrachtgever en uitvoerder, meestal met
  een relatie, soms zonder; bij ketentoezicht de vervoerder, producent en ontvanger van één transport):
  elke vaststelling noemt alleen de belanghebbenden die bij wat ze vaststelt betrokken zijn, en elk feit
  alleen de belanghebbenden die bij dat feit betrokken zijn. Het **feit** is de scheidingslijn voor het
  pv (UC16): wie niet bij hetzelfde feit betrokken is, ontvangt elkaars pv niet (beslisdocument, A19).
- **4a. Oordeel later**: het oordeel mag leeg blijven (*nog te bepalen* is geen zesde waarde), bv. tot
  na de analyse (UC11) of na overleg. Zo'n vaststelling hangt nog aan geen feit. Het oordeel is
  verplicht om de controle af te sluiten (UC12).
- **4b. Ander oordeel over een feit dat al vastligt**: een feit ligt vast vanaf het opmaken van het pv
  of verslag van vaststelling (UC16). Komt een latere vaststelling bij hetzelfde feit tot een andere
  kwalificatie, dan blijft de soort van het feit ongewijzigd; het nieuwe oordeel staat op de
  vaststelling en gaat als aanvullende inlichting in een navolgend stuk. Zolang er geen pv of verslag
  is, kan het feit nog gewijzigd worden (beslisdocument, A2 en A19).
- **5a. Een feit dat blijft duren** (bv. exploiteren zonder vergunning, nog steeds bij een opvolgcontrole):
  de vaststelling wordt gekoppeld aan het bestaande vastgesteld feit. Eén vastgesteld feit kan zo
  meerdere vaststellingen op verschillende tijdstippen hebben; ze gaan met een navolgend pv of verslag
  van vaststelling in het bestaande dossier (UC16).
- **5b. Nieuw feit**: alleen als het feit stopte en opnieuw begint, als er een andere vermoedelijke
  overtreder is (bv. na een overname), of als er al een beslissing is over het vorige feit. Een nieuw
  feit komt in een waarschuwing of een aanvankelijk pv of verslag van vaststelling en opent een nieuw
  handhavingsdossier (beslisdocument, A2).
- **5c. Van dreigende schending naar feit**: bij een eerdere controle was het oordeel *dreigende
  schending* (geen feit); nu is het een schending. Er ontstaat een nieuw feit dat verwijst naar de
  eerdere vaststelling, zodat de voorgeschiedenis zichtbaar blijft. Een dreigende schending is geen
  feit-in-wording (beslisdocument, A19).
- **5d. Afwijkende belanghebbende bij een bestaand feit** (bv. na een overname een nieuwe exploitant):
  het systeem signaleert alleen dat de belanghebbenden van de vaststelling en van het feit verschillen.
  De toezichthouder lost het zelf op met de regels van 5b: een andere vermoedelijke overtreder betekent
  een nieuw feit (beslisdocument, A19).
- **6a. Rechtsbrononderdeel later**: mag, maar is verplicht om de controle af te sluiten.
- **7a. Emissiepunt ontbreekt in RIEPR of TOBE**: de vaststelling wordt zonder emissiepunt
  geregistreerd, met locatie, foto en omschrijving; de taak om het punt in TOBE aan te maken en te
  koppelen staat open (UC07, 4c). UC12 en UC16 waarschuwen zolang het ontbreekt.
- **8a. In bewaring nemen** (Kaderdecreet, art. 17): de toezichthouder neemt dieren, voorwerpen,
  dragers van informatie of documenten die voor het bewijs van belang zijn in bewaring, of brengt ze op
  een andere wijze in zekerheid, zo nodig met verzegeling. Hij maakt zo spoedig mogelijk, zo mogelijk
  ter plaatse, een **akte van bewaring** op en bezorgt de houder meteen een afschrift. Hoe de applicatie
  dat registreert: beslisdocument, B16.

## Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| **T08 vaststelling geregistreerd** | UC09 (volgende), UC07, UC10 terreinwerk beëindigen, UC12 controle afsluiten |
| **T25 feit afgehandeld** (een actiepunt afgesloten waardoor het laatste open spoor sluit: herstel via het attest (UC26), of sanctie bij regularisatie binnen de termijn van een waarschuwing) | UC26 vervolgstap registreren, UC28 handhavingsdossier afsluiten |

## Gegevens

Vaststelling (omschrijving, oordeel of nog geen, tijdstip, toezichthouder, controle, 0..n waarnemingen
uit UC07, belanghebbenden met hoedanigheden (zonder VHP-rol), locatie (identificator uit het
basisregister of niet-gespecificeerd), stukken, bij een dreigende schending optioneel een
rechtsbrononderdeel). Vastgesteld feit (nieuw of bestaand; soort, bij GPBV of Seveso het kenmerk *ernstige schending*, eventueel de eerdere vaststelling met dreigende schending,
belanghebbenden met VHP-rol en hoedanigheden, rechtsbrononderdeel (ELI én Vlaamse Codex document en
artikel), vastgelegd ja/nee). Actiepunt (status, datum afsluiting, opvolgend actiepunt).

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
| `vastgesteldFeit.soort` | soort van het feit, uit het oordeel: misdrijf, inbreuk, normschending; *dreigende schending* en *controle geen schending* (`CONTROLE_GEEN_SCHENDING`) gaan niet naar het VHP (beslisdocument, A1 en A19) |
| `vastgesteldFeit.datumVaststelling` | datum van het tijdstip van vaststelling |
| rollen (`/vermoedelijke-overtreders`, `/andere-belanghebbenden`, …) | belanghebbenden van het feit met VHP-rol (en hoedanigheden); de belanghebbenden van de vaststelling gaan niet naar het VHP |
| `PostLocatieDto` | locatie: `objectId` van gebouw, gebouweenheid, perceel (capakey) of adres; of een adres zonder structuur (NIS-code, straat, huisnummer, postcode); of niet gespecificeerd (NIS-code van de gemeente, punt in Lambert 72) (beslisdocument, C2 en C3) |
| `PostRechtsbrononderdeelDto` (`referentieVlaamseCodexDocument`, `…Artikel`) | rechtsbrononderdeel |

## Bron

Userflow *controle registreren*: "registreer vaststellingen → koppel belanghebbenden → koppel aan
actiepunten (optioneel) → actiepunt afsluiten? → opvolgend actiepunt formuleren → koppel
rechtsbrononderdeel → koppel locatie → koppel stukken", met de regels voor oordeel en
rechtsbrononderdeel uit de notities. Vervolgstappen: `analyse/beslisdocument.md`, deel E.

## Open vragen

In het [beslisdocument](../../../../analyse/beslisdocument.md): A1, A2. Beslist: A19.
