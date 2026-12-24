# Workshop 1: drivers en vertrekpunt (pre-read)

**Stand:** ontwerp (17/12/2026), te controleren door de tech lead. Leestijd ±30 minuten.

**Doel van de workshop:** samen vastleggen waaraan de architectuur van DBS moet voldoen, en wat we
overnemen uit bbp en ARMOS. Alles wat volgt (workshop 2–5) toetst aan wat hier beslist wordt.

**Zo lees je dit.** Per beslispunt staat de aanbeveling bovenaan, met haar aannames, wat haar zou
omkeren en haar zwakste punt. Ze is een strawman: bedoeld om tegenaan te duwen. In de workshop zegt
iedereen per punt *akkoord* of *challenge*; de tijd gaat naar de challenges.

## Agenda (±2 uur)

| Tijd | Punt |
|---|---|
| 10' | Kader: doel van de reeks, werkwijze ([README](../../README.md)), het domein in vijf minuten (deel A) |
| 45' | **W1-1** Kwaliteitsattributen en hun rangorde (deel B) |
| 40' | **W1-2** Het vertrekpunt uit bbp en ARMOS: wat zetten we open? (deel C) |
| 10' | **W1-3** Afbakening (deel D) |
| 15' | Verdeling van de open punten over workshop 2–5 (deel E); beslist / open / actie |

Ook vooraf te lezen, als naslag: [`platform.md`](../../platform.md) (wat vastligt, niet ter
discussie) en de [C4-context](../../diagrammen/c4-context.md) (ontwerp voor workshop 2).

---

## Deel A — Het domein in vijf minuten

DBS ondersteunt de toezichthouders van het departement Omgeving (inspecteurs), van de **aanleiding**
(klacht, melding, opdracht) tot het **afsluiten van het handhavingsdossier**. De analyse beschrijft dat
als **een keten van 43 use cases** die op elkaar aansluiten via **28 benoemde toestanden** (T01–T28);
drie daarvan zijn rustpunten waar het werk mag blijven liggen ([use-cases.md](../../../analyse/use-cases.md)).

| Groep | Use cases | Wat er gebeurt |
|---|---|---|
| Voorbereiding | UC01–UC04 | aanleiding registreren, controle plannen en voorbereiden, monstername voorbereiden |
| Uitvoering | UC05–UC12 | controle starten (op het terrein of administratief), inspectietypes afhandelen, monsters nemen, vaststellingen registreren, controle afsluiten |
| Bestuursdocumenten | UC13–UC19 | controleverslag, raadgeving, waarschuwing, pv of verslag van vaststelling, publieke schade, beslissingen, herstel |
| Documentketen | UC20–UC23 | nalezen (HHM), **gekwalificeerd ondertekenen**, **opladen in het VHP**, kennisgeving |
| Opvolging | UC24–UC32 | **termijnen in werkdagen** bewaken, meldingen van uitvoering, vervolgstappen, VHP-notificaties, afsluiten, overdrachten |
| Ondersteunend | UC91–UC96 | notities, taken, werkvoorraad, stukken, dossiers raadplegen |
| Beheer, rapportering | UC81–UC84, UC71 | sjablonen, formulieren, keuzelijsten, controleprogramma; kerncijfers |

**Wat DBS bijzonder maakt**

- **Het VHP is de spil.** Vaststellingen, stukken en beslissingen moeten naar het Vlaams
  Handhavingsplatform; anderen (parket, beboetingsinstantie) werken er verder op. DBS bouwt het domein
  van het VHP niet na (sancties, recidive) en leest alle dossiers van onze entiteit in (UC31).
- **Juridische documenten.** Bestuursdocumenten worden gekwalificeerd elektronisch ondertekend; na
  ondertekening ligt de inhoud vast. Termijnen zijn wettelijk en in werkdagen.
- **De gebruikers.** Inspecteurs van 30 tot 60 jaar, weinig technisch, gewoon aan pen en papier.
  Werken op het terrein kan mobiel, maar is **nooit verplicht**: achteraf registreren op een pc kan
  altijd (afspraak 11/12/2026).
- **Incrementeel.** Release 0 is de technische basis; release 1 brengt de hele keten van controle tot
  in het VHP voor een pilotgroep (één provincie); de uitrol naar iedereen is release 6
  ([releaseplan](../../../analyse/releaseplan.yml), voorstel). Elke release moet bruikbaar zijn.
- **De analyse is niet af.** Use cases en beslissingen veranderen nog; het domeinmodel wordt later
  afgeleid uit de use cases.

---

## Deel B — W1-1: kwaliteitsattributen

**De vraag.** Welke kwaliteitsattributen sturen de architectuur van DBS, en in welke volgorde? Bij een
afweging in een latere workshop (bv. eenvoud tegenover offline werken) beslist deze rangorde.

**Hoe:** per attribuut een concreet scenario (bron, prikkel, verwachte respons, meetbaar), afgeleid uit
de analyse. In de workshop: scenario's aanscherpen, ontbrekende toevoegen, en de top vijf rangschikken.
Het resultaat is de **utility tree** (`../../adr/0001-kwaliteitsattributen.md`).

### Voorstel van scenario's

| # | Attribuut | Scenario | Waar in de analyse |
|---|---|---|---|
| K1 | **Juridische integriteit en traceerbaarheid** | Een ondertekend bestuursdocument wordt nooit meer gewijzigd; van elk stuk en elke vaststelling is na jaren te reconstrueren wie wat wanneer deed, ook bij een beroep. | T16, UC21, A8; Kaderdecreet art. 4 en 70 |
| K2 | **Betrouwbare doorgifte aan het VHP** | Als het VHP een call weigert of onbereikbaar is, gaat niets verloren: de toezichthouder krijgt een taak (T18), een nieuwe poging maakt geen dubbel dossier, en de VHP-id's van geslaagde calls blijven bewaard. | UC22, UC23, T18, T20 |
| K3 | **Bruikbaarheid voor de doelgroep** | Een toezichthouder die van pen en papier komt, registreert na een korte opleiding zelfstandig een controle met een vaststelling en maakt er een waarschuwing van, in de taal van de business (thesaurus). | doelgroep; V18 |
| K4 | **Wijzigbaarheid** | Een gewijzigde use case, een nieuwe release van de VHP-API of een nieuwe soort bestuursdocument raakt één module en vraagt geen migratie van bestaande dossiers buiten die module. | use cases niet finaal; `bronnen/vhp/` (API-release) |
| K5 | **Privacy en verantwoording** | Elke raadpleging van een dossier of stuk is gelogd (wie, wat, wanneer) en door functioneel beheer en de DPO raadpleegbaar; persoonsgegevens worden bewaard volgens de beheersregels. | V10, V16, V24, A17 |
| K6 | **Correcte termijnen** | Een termijn in werkdagen houdt rekening met de wettelijke feestdagen; een verstreken termijn levert de dag zelf een taak of een volgende stap op. | UC24, V25 |
| K7 | **Werken op het terrein** | Een toezichthouder registreert op een tablet de start van een controle met de locatie van het toestel en neemt foto's; is er geen netwerk, dan kan hij het dossier toch raadplegen (V23) en registreert hij achteraf. | UC05, V14, V23 |
| K8 | **Beschikbaarheid bij uitval van externe systemen** | Als Digitaal Ondertekenen of het VHP uitvalt, kan de toezichthouder verder werken; voor ondertekenen is er de noodprocedure. | UC21 (noodprocedure), UC22 |
| K9 | **Configureerbaarheid door functioneel beheer** | Functioneel beheer voegt een sjabloon, een inspectieformulier of een keuzewaarde toe, test en activeert het met een ingangsdatum, zonder release. | UC81–UC83 |
| K10 | **Testbaarheid** | De hele keten (controle → document → VHP → opvolging) is automatisch te testen zonder echte externe systemen, met fictieve gegevens. | dev B; CLAUDE.md, *Fictieve gegevens* |
| K11 | **Beheerbaarheid en zuinigheid** | DBS draait binnen het quotum van het platform (max. twee replicas), met een databank, zonder extra infrastructuur tenzij een attribuut hierboven het vraagt. | [`platform.md`](../../platform.md) |
| K12 | **Uitwisselbaarheid van gegevens** | De gegevens zijn aan te leveren aan het dataplatform en, waar het domeinmodel het vraagt, als linked data volgens de ontologie van de analyse. | V20, UC71; CLAUDE.md, fase 2–3 |

### Aanbeveling: rangorde van de top vijf

1. **K1 juridische integriteit en traceerbaarheid**
2. **K2 betrouwbare doorgifte aan het VHP**
3. **K3 bruikbaarheid voor de doelgroep**
4. **K4 wijzigbaarheid**
5. **K5 privacy en verantwoording**

De overige zijn eisen waaraan voldaan moet worden, maar die bij een afweging niet winnen.

- **Aannames:** fouten in documenten of in de doorgifte aan het VHP hebben juridische gevolgen (een
  vernietigde beslissing, een verjaard feit), fouten in de bediening "alleen" kost tijd; de analyse
  blijft de komende releases veranderen.
- **Wat het zou omkeren:** als de business offline registreren op het terrein toch als kern ziet (nu
  is mobiel nooit verplicht en staat alleen offline *raadplegen* in V23), stijgt K7 naar de top vijf,
  met grote gevolgen voor de containers (workshop 3). Als de pilot vooral op adoptie beoordeeld wordt,
  gaat K3 naar één.
- **Zwakste punt:** K3 op drie lijkt laag voor een doelgroep die van pen en papier komt. Het argument:
  bruikbaarheid wordt vooral beslist in het ontwerp van de schermen, minder in de architectuur; K1 en
  K2 kunnen achteraf moeilijk hersteld worden.

---

## Deel C — Het vertrekpunt uit bbp en ARMOS

**De vraag.** Wat bbp en armos-registraties gemeen hebben, geldt als vertrekpunt voor DBS (beslist
17/12/2026). Welke elementen wil het team **openzetten** om ze voor DBS opnieuw af te wegen? Wat
openstaat, wordt een beslispunt in een volgende workshop; de rest gaat in één verzamel-ADR
(`../../adr/0002-vertrekpunt-bbp-armos.md`).

**Hoe:** per fiche zegt iedereen *overnemen* of *open*, met één zin waarom. Eén stem voor *open*
volstaat om een punt open te zetten. Waar bbp en ARMOS verschillen, staat het punt al open.

Het platform zelf (Kubernetes, Keycloak, Vault, Jenkins, databank op een VM, dataplatform) ligt vast en
staat niet in deze lijst.

### C1. Projectopbouw

- **Wat:** één Maven-module `app` op `cumuli-spring-boot-parent`, met de frontend erin
  (`app/src/main/webapp`, gebouwd via de frontend-maven-plugin), en een apart `migrate`-image voor Flyway.
- **Waar:** bbp `pom.xml`, `migrate/Dockerfile`; armos-registraties idem.
- **Aanbeveling: overnemen.**
- **Aannames:** één team, één deploybare eenheid; de frontend wordt alleen door DBS gebruikt.
- **Wat het zou omkeren:** een aparte terrein-app (zie K7) of een frontend die los van de backend
  moet uitbrengen.
- **Zwakste punt:** een grote app met 40+ use cases in één module kan de grenzen tussen modules laten
  vervagen; dat vangen we op met modules binnen de app (workshop 4), niet met Maven-modules.

### C2. CQS via cumuli

- **Wat:** command- en query-records met een `*Handler` (`cumuli-cqs-*`), schrijflogica in een
  `*Service`, querycondities via RSQL.
- **Waar:** bbp `app/src/main/java/.../bbp/dossier/`; armos-registraties `loket/`.
- **Aanbeveling: overnemen.**
- **Aannames:** het team kent het patroon; elke use case wordt een of enkele commands, wat goed past
  bij de keten van toestandsovergangen; de component zit in de trein en wordt onderhouden.
- **Wat het zou omkeren:** als het team de boilerplate voor eenvoudig beheer (UC81–UC83) of de
  afhankelijkheid van een interne library zwaarder vindt wegen dan de uniformiteit.
- **Zwakste punt:** CQS zegt niets over waar de regels van de toestandsmachine leven; dat blijft een
  open punt voor workshop 4, ongeacht deze keuze.

### C3. Persistentie: JPA met Envers om te schrijven, jOOQ om te lezen, Flyway

- **Wat:** schrijven via JPA/Hibernate met Envers-audit (`_aud`-tabellen), lezen via jOOQ (code
  gegenereerd tegen een Testcontainer), migraties met Flyway (`V…` en repeatables voor functies en views).
- **Waar:** bbp `JooqCodegen.java`, `db/migration/`; armos-registraties `docs/database.md`.
- **Aanbeveling: overnemen.**
- **Aannames:** Envers draagt bij aan K1 (wie wijzigde wat); jOOQ past bij de vele lijsten en
  zoekschermen (werkvoorraad, dossiers raadplegen).
- **Wat het zou omkeren:** als workshop 4 beslist dat het schema uit de ontologie gegenereerd wordt
  (ODDToolkit); dan staan Flyway en Envers opnieuw ter discussie.
- **Zwakste punt:** Envers logt wijzigingen, geen raadplegingen; V10 vraagt een eigen oplossing
  (workshop 5).

### C4. API-stijl — staat al open

- **bbp:** GraphQL (spring-graphql, `*.graphqls`, `*Graph.java`) met SSE voor live updates; REST voor
  enkele endpoints.
- **ARMOS:** REST (Spring MVC), de frontend valideert met zod; geen OpenAPI.
- **Voorstel:** naar workshop 3. Te bekijken daar: de vele samengestelde schermen (dossieroverzicht,
  werkvoorraad) tegenover eenvoud en caching; OpenAPI om TypeScript-types te genereren; `cqs-graphql`
  bestaat al in de trein.

### C5. Frontend: Lit in TypeScript met `@domg-wc` (Flux)

- **Wat:** Lit 3 in TypeScript, componenten `@domg-wc/components` en `@domg-wc/styles` (huisstijl van de
  Vlaamse overheid), `@lit-labs/router`, `@lit/context`, `@lit/task`; architectuurregels met ArchUnitTS.
- **Waar:** armos-registraties `app/src/main/webapp/` (bbp gebruikt dezelfde stack in JavaScript).
- **Aanbeveling: overnemen, in TypeScript zoals ARMOS.**
- **Aannames:** de huisstijl is verplicht of gewenst; de componenten volstaan voor formulieren op een
  tablet.
- **Wat het zou omkeren:** als werken op het terrein (K7) een offline-first app vraagt (service worker,
  lokale opslag); dat verandert de opbouw, niet noodzakelijk de componenten.
- **Zwakste punt:** de componentbibliotheek is gemaakt voor kantoorschermen; de bruikbaarheid op een
  tablet voor deze doelgroep is niet getest.

### C6. Achtergrondwerk: ShedLock, db-scheduler of outbox

- **bbp:** db-scheduler (met UI, payloads als JSON in de databank) en ShedLock; Hazelcast voor cluster
  en cache.
- **ARMOS:** een transactionele outbox met backoff, ShedLock-cronjobs, bediening via JMX.
- **Voorstel:** staat al open (de twee verschillen); naar workshop 2 (VHP-doorgifte en inlezing) en
  workshop 3. Geen message broker: het platform heeft er geen.

### C7. Teststack

- **Wat:** JUnit met Testcontainers (echte Postgres, MinIO, Elasticsearch), externe systemen gestubd
  met MockWebServer, `*Mother`-builders en een `MutableClock`; frontend met Vitest en Cypress-componenttests.
- **Waar:** bbp `AbstractBaseTest`, `AbstractEnd2EndTest`; armos-registraties `AbstractBaseIntegrationTest`.
- **Aanbeveling: overnemen als basis;** de teststrategie zelf (piramide, end-to-end over de keten,
  contracttests met het VHP en het dataplatform) is workshop 5.
- **Aannames:** geen nood aan end-to-end-tests in de browser over de hele keten.
- **Wat het zou omkeren:** als de keten over vele schermen zo kritiek is (K1, K2) dat alleen een
  browsertest (Playwright) het vertrouwen geeft.
- **Zwakste punt:** de `MutableClock` moet ook werkdagen en feestdagen dekken (V25).

### C8. Documenten uit sjablonen en opslag van stukken

- **bbp:** stukken op S3/MinIO (storage-starter), pdf met Thymeleaf en flying-saucer.
- **Analyse:** Carbone-POC voor sjablonen (V11); sjablonen beheerd door functioneel beheer (UC81).
- **Voorstel:** staat open (de analyse wijst een andere richting); naar workshop 3.

### C9. Zoeken

- **bbp:** Elasticsearch (V08 vermeldt een opzet met Elastic). ARMOS: geen.
- **Voorstel:** staat open; naar workshop 3 (Elasticsearch of Postgres full-text, tegenover K11).

---

## Deel D — W1-3: afbakening

**De vraag.** Bevestigen we wat buiten de architectuur van DBS valt?

**Aanbeveling: ja, buiten scope zijn:**

- het domein van het VHP nabouwen: handhavingsbeslissing, sanctiedossier, kennisgeving, recidive (CLAUDE.md, A3);
- onmiddellijke inning, oude VCRO-dossiers van vóór 1/4/2026, het gemeentelijk vergunningenregister (A3);
- de migratie uit de huidige systemen, behalve als optionele stap helemaal op het einde (V27, A18);
- verplicht mobiel werken: mobiel kan, achteraf registreren op een pc moet altijd kunnen (A5);
- eigen rapportering naast het dataplatform: kerncijfers via het datalake (UC71).

- **Aannames:** de afspraken van de analyse van 9–16/12/2026 blijven gelden.
- **Wat het zou omkeren:** een beslissing van de business om toch offline te registreren of zelf te
  rapporteren.
- **Zwakste punt:** "mobiel nooit verplicht" kan in de praktijk toch "mobiel is de norm" worden zodra
  de pilot het gebruikt; dan schiet een architectuur zonder offline tekort.

---

## Deel E — Verdeling van de open punten

Kandidaat-beslispunten voor de volgende workshops. In de workshop vullen we aan met wat in deel C
opengezet wordt.

| Workshop | Kandidaat-beslispunten |
|---|---|
| 2 Context en integraties | VHP-doorgifte (synchroon of via outbox, idempotentie, foutpad T18); inlezing uit het VHP (V07) en notificaties (UC27); clients voor VHP en Digitaal Ondertekenen hergebruiken; basisregisters live of gecachet; TOBE (V19); aanlevering aan het dataplatform en codelijsten ([onderzoeksnota](../../onderzoek/datalake-codelijsten-bronnen.md)); bron van exploitatiegegevens (A4) |
| 3 Containers en bouwstenen | API-stijl (C4); zoeken (C9); documenten en opslag (C8); werken op het terrein en offline (V14, V23); achtergrondwerk (C6) |
| 4 Binnenkant van de applicatie | modules uit het domeinmodel; waar de toestandsmachine T01–T28 leeft; transactiegrenzen (ondertekenen en opladen); hoe het domeinmodel in de code komt (ODDToolkit-generatie); frontendopbouw; configureerbaarheid (UC81–UC83) |
| 5 Transversaal en test | rollen en rechten met team en provincie (V05); logging van raadplegingen (V10); ondertekenen en noodprocedure (V12); werkdagkalender (V25); teststrategie en contracttests |

---

## Na de workshop

- `../../adr/0001-kwaliteitsattributen.md`: de utility tree met de rangorde.
- `../../adr/0002-vertrekpunt-bbp-armos.md`: wat we overnemen.
- `verslag.md`: beslist / open / actie, met de geopende punten en de parkeerlijst.

## Parkeerlijst

| # | Vraag | Gevraagd door | Resultaat |
|---|---|---|---|
| | | | |
