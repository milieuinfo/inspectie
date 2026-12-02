# VHP: velden die de inspectie-applicatie doorgeeft

*Gegenereerd door [`scripts/vhp_codelijsten.py`](scripts/vhp_codelijsten.py) uit de OpenAPI van de dossier-module (release R115); niet met de hand wijzigen.*

Per payload die de applicatie naar het VHP stuurt: elk veld, of het verplicht is (*ja*) en zijn type. Een codelijst staat als SKOS in `vhp.ttl`. Geneste objecten staan met hun pad (tot twee niveaus diep). Wat hier verplicht is, moet de applicatie kunnen invullen; de afstemming met de thesaurus staat in [`vhp-afstemming.md`](../../vhp-afstemming.md).

## Vaststellingen

### PostHandhavingsdossierDto

Gebruikt in `POST /aansluiter/v1/handhavingsdossiers`.

| Veld | Verplicht | Type |
|---|---|---|
| `internNummerInspectiedienst` |  | string |
| `internNummerParket` |  | string |
| `internNummerHerstelinstantie` |  | string |
| `dossierverantwoordelijke` |  | string |

### PostVastgesteldFeitDto

Gebruikt in `POST /aansluiter/v1/vastgestelde-feiten`.

| Veld | Verplicht | Type |
|---|---|---|
| `handhavingsdossierId` | ja | string (uuid) |
| `vastgesteldFeit` | ja | `VastgesteldFeitDto` |
| `vastgesteldFeit.omschrijving` | ja | string |
| `vastgesteldFeit.soort` | ja | codelijst `VastgesteldFeitSoortEnum` |
| `vastgesteldFeit.datumVaststelling` | ja | string (date) |
| `vastgesteldFeit.periodeInformatie` |  | `VastgesteldFeitPeriodeInformatieDto` |
| `vastgesteldFeit.periodeInformatie.periode` |  | `OpenPeriodeDto` |
| `vastgesteldFeit.periodeInformatie.omschrijving` |  | string |

### PostBelanghebbendeDto

Gebruikt in `POST /aansluiter/v3/belanghebbenden`.

| Veld | Verplicht | Type |
|---|---|---|
| `natuurlijkPersoon` |  | `PostBelanghebbendeNatuurlijkPersoonDto` |
| `natuurlijkPersoon.insz` |  | string |
| `natuurlijkPersoon.andereIdentificatienummers` |  | lijst van `NatuurlijkPersoonAnderIdentificatienummerDto` |
| `natuurlijkPersoon.andereIdentificatienummers.type` | ja | codelijst `NatuurlijkPersoonAnderIdentificatienummerTypeEnum` |
| `natuurlijkPersoon.andereIdentificatienummers.waarde` | ja | string |
| `natuurlijkPersoon.voornamen` |  | lijst van string |
| `natuurlijkPersoon.naam` |  | string |
| `natuurlijkPersoon.geboortedatum` |  | string (date) |
| `natuurlijkPersoon.geboorteplaats` |  | `GeboorteplaatsDto` |
| `natuurlijkPersoon.geboorteplaats.gemeentenaam` |  | string |
| `natuurlijkPersoon.geboorteplaats.land` | ja | string |
| `natuurlijkPersoon.nationaliteiten` |  | lijst van string |
| `natuurlijkPersoon.datumOverlijden` |  | string (date) |
| `natuurlijkPersoon.verblijfplaats` |  | `PostBelanghebbendeAdresDto` |
| `natuurlijkPersoon.verblijfplaats.straatnaam` | ja | string |
| `natuurlijkPersoon.verblijfplaats.huisnummer` | ja | string |
| `natuurlijkPersoon.verblijfplaats.busnummer` |  | string |
| `natuurlijkPersoon.verblijfplaats.postcode` | ja | string |
| `natuurlijkPersoon.verblijfplaats.gemeentenaam` | ja | string |
| `natuurlijkPersoon.verblijfplaats.land` | ja | string |
| `rechtspersoon` |  | `PostBelanghebbendeRechtspersoonDto` |
| `rechtspersoon.ondernemingsnummer` |  | string |
| `rechtspersoon.andereIdentificatienummers` |  | lijst van `RechtspersoonAnderIdentificatienummerDto` |
| `rechtspersoon.andereIdentificatienummers.type` | ja | codelijst `RechtspersoonAnderIdentificatienummerTypeEnum` |
| `rechtspersoon.andereIdentificatienummers.waarde` | ja | string |
| `rechtspersoon.naam` |  | string |
| `rechtspersoon.afgekorteNaam` |  | string |
| `rechtspersoon.commercieleNaam` |  | string |
| `rechtspersoon.maatschappelijkeZetel` |  | `PostBelanghebbendeAdresDto` |
| `rechtspersoon.maatschappelijkeZetel.straatnaam` | ja | string |
| `rechtspersoon.maatschappelijkeZetel.huisnummer` | ja | string |
| `rechtspersoon.maatschappelijkeZetel.busnummer` |  | string |
| `rechtspersoon.maatschappelijkeZetel.postcode` | ja | string |
| `rechtspersoon.maatschappelijkeZetel.gemeentenaam` | ja | string |
| `rechtspersoon.maatschappelijkeZetel.land` | ja | string |
| `overheidsdienst` |  | `PostBelanghebbendeOverheidsdienstDto` |
| `overheidsdienst.ovoCode` | ja | string |

### BelanghebbendeIdDto

Gebruikt in `POST /aansluiter/v1/publieke-schades/{publiekeSchadeId}/parketten`, `POST /aansluiter/v1/publieke-schades/{publiekeSchadeId}/vermoedelijke-overtreders`, `POST /aansluiter/v1/vastgestelde-feiten/{vastgesteldFeitId}/beboetingsinstanties`, `POST /aansluiter/v1/vastgestelde-feiten/{vastgesteldFeitId}/herstelinstanties`, `POST /aansluiter/v1/vastgestelde-feiten/{vastgesteldFeitId}/inspectiediensten`, `POST /aansluiter/v1/vastgestelde-feiten/{vastgesteldFeitId}/parketten`, `POST /aansluiter/v1/vastgestelde-feiten/{vastgesteldFeitId}/vermoedelijke-overtreders`.

| Veld | Verplicht | Type |
|---|---|---|
| `belanghebbendeId` | ja | string (uuid) |

### AndereBelanghebbendeIdDto

Gebruikt in `POST /aansluiter/v1/publieke-schades/{publiekeSchadeId}/andere-belanghebbenden`, `POST /aansluiter/v2/vastgestelde-feiten/{vastgesteldFeitId}/andere-belanghebbenden`.

| Veld | Verplicht | Type |
|---|---|---|
| `belanghebbendeId` | ja | string (uuid) |
| `hoedanigheid` |  | string |

### PostLocatieDto

Gebruikt in `POST /aansluiter/v1/publieke-schades/{publiekeSchadeId}/locaties`, `POST /aansluiter/v1/sanctiedossiers/{sanctiedossierId}/vervolgde-feiten/{vervolgdFeitId}/locaties`, `POST /aansluiter/v1/vastgestelde-feiten/{vastgesteldFeitId}/locaties`.

| Veld | Verplicht | Type |
|---|---|---|
| `gebouw` |  | `PostLocatieMetObjectIdDto` |
| `gebouw.omschrijving` |  | string |
| `gebouw.objectId` | ja | string |
| `gebouweenheid` |  | `PostLocatieMetObjectIdDto` |
| `gebouweenheid.omschrijving` |  | string |
| `gebouweenheid.objectId` | ja | string |
| `perceel` |  | `PostLocatieMetObjectIdDto` |
| `perceel.omschrijving` |  | string |
| `perceel.objectId` | ja | string |
| `adres` |  | `PostLocatieMetObjectIdDto` |
| `adres.omschrijving` |  | string |
| `adres.objectId` | ja | string |
| `adresNietGestructureerd` |  | `PostLocatieAdresNietGestructureerdDto` |
| `adresNietGestructureerd.omschrijving` |  | string |
| `adresNietGestructureerd.niscode` | ja | string |
| `adresNietGestructureerd.adres` | ja | `PostLocatieNietGestructureerdAdresDto` |
| `adresNietGestructureerd.adres.straatnaam` | ja | string |
| `adresNietGestructureerd.adres.huisnummer` | ja | string |
| `adresNietGestructureerd.adres.busnummer` |  | string |
| `adresNietGestructureerd.adres.postcode` | ja | string |
| `nietGespecifieerd` |  | `PostLocatieNietGespecifieerdDto` |
| `nietGespecifieerd.omschrijving` |  | string |
| `nietGespecifieerd.gemeenteNiscode` | ja | string |
| `nietGespecifieerd.capakey` |  | string |
| `nietGespecifieerd.adres` |  | `PostLocatieAdresvoorstellingDto` |
| `nietGespecifieerd.adres.straatnaam` |  | string |
| `nietGespecifieerd.adres.huisnummer` |  | string |
| `nietGespecifieerd.adres.busnummer` |  | string |
| `nietGespecifieerd.adres.postcode` |  | string |
| `nietGespecifieerd.adres.gemeentenaam` |  | string |
| `nietGespecifieerd.center` |  | `PointDto` |
| `nietGespecifieerd.center.x` | ja | string |
| `nietGespecifieerd.center.y` | ja | string |
| `nietGespecifieerd.boundingBox` |  | lijst van lijst van `PointDto` |

### PostRechtsbrononderdeelDto

Gebruikt in `POST /aansluiter/v1/publieke-schades/{publiekeSchadeId}/rechtsbrononderdelen`, `POST /aansluiter/v2/sanctiedossiers/{sanctiedossierId}/vervolgde-feiten/{vervolgdFeitId}/rechtsbrononderdelen`, `POST /aansluiter/v2/vastgestelde-feiten/{vastgesteldFeitId}/rechtsbrononderdelen`.

| Veld | Verplicht | Type |
|---|---|---|
| `referentieVlaamseCodexDocument` | ja | number |
| `referentieVlaamseCodexArtikel` | ja | number |
| `typeDocument` |  | codelijst `TypeWetgevingDocumentEnum` |
| `type` |  | codelijst `TypeRechtsbrononderdeelEnum` |
| `omschrijving` |  | string |
| `inwerkingtreding` |  | string (date) |

### PostStukDtoV4

Gebruikt in `POST /aansluiter/v4/stukken`.

| Veld | Verplicht | Type |
|---|---|---|
| `metadata` | ja | `PostStukMetadataDtoV4` |
| `metadata.soort` | ja | codelijst `StukSoortEnum` |
| `metadata.typeBestuursdocument` | ja | codelijst `TypeBestuursdocumentEnumV3` |
| `metadata.bewijsVaststelling` |  | `BewijsVaststellingDto` |
| `metadata.bewijsVaststelling.type` | ja | codelijst `TypePvEnum` |
| `metadata.bewijsVaststelling.nummer` |  | string |
| `metadata.inhoud` | ja | string |
| `metadata.taal` |  | codelijst `TaalEnum` |
| `metadata.internNummer` |  | string |
| `metadata.organisatie` |  | string |
| `metadata.politie` |  | boolean |
| `metadata.volledigeHandtekeningVerwijderen` |  | boolean |
| `documentinhoud` |  | string (binary) |
| `audioVideoUpload` |  | `PostStukAudioVideoUploadDto` |
| `audioVideoUpload.audioVideoUploadId` | ja | string (uuid) |

### PostVastgesteldFeitStukDto

Gebruikt in `POST /aansluiter/v1/vastgestelde-feiten/{vastgesteldFeitId}/stukken`.

| Veld | Verplicht | Type |
|---|---|---|
| `stukId` | ja | string (uuid) |

## Maatregelen en herstel

### PostMaatregelendossierDto

Gebruikt in `POST /aansluiter/v1/maatregelendossiers`.

| Veld | Verplicht | Type |
|---|---|---|
| `vastgesteldFeitIds` | ja | lijst van string (uuid) |
| `dossiernummerHerstelinstantie` |  | string |
| `dossiernummerParket` |  | string |

### PostPubliekeSchadeDto

Gebruikt in `POST /aansluiter/v1/publieke-schades`.

| Veld | Verplicht | Type |
|---|---|---|
| `maatregelendossierId` | ja | string (uuid) |
| `omschrijving` | ja | string |
| `rechtstreekseImpactOnroerendeGoederen` | ja | boolean |
| `impactSpecifiekeGebouweenheid` |  | boolean |
| `datumVaststelling` | ja | string (date) |

### PostPubliekeSchadeBeslissingDtoV2

Gebruikt in `POST /aansluiter/v2/publieke-schade-beslissingen`.

| Veld | Verplicht | Type |
|---|---|---|
| `aanmaning` |  | `PostPubliekeSchadeBeslissingAanmaningDto` |
| `aanmaning.publiekeSchadeIds` | ja | lijst van string (uuid) |
| `aanmaning.adressantIds` | ja | lijst van string (uuid) |
| `aanmaning.datumBeslissing` | ja | string (date) |
| `aanmaning.datumBeslissingDefinitief` |  | string (date) |
| `aanmaning.soortMaatregelen` |  | lijst van codelijst `SoortMaatregelEnum` |
| `aanmaning.einddatum` |  | string (date) |
| `aanmaning.stukId` | ja | string (uuid) |
| `herstelprocedure` |  | `PostPubliekeSchadeBeslissingHerstelprocedureDto` |
| `herstelprocedure.publiekeSchadeIds` | ja | lijst van string (uuid) |
| `herstelprocedure.adressantIds` | ja | lijst van string (uuid) |
| `herstelprocedure.datumBeslissing` | ja | string (date) |
| `herstelprocedure.stukId` | ja | string (uuid) |
| `herstelschikking` |  | `PostPubliekeSchadeBeslissingHerstelschikkingDtoV2` |
| `herstelschikking.publiekeSchadeIds` | ja | lijst van string (uuid) |
| `herstelschikking.adressantIds` | ja | lijst van string (uuid) |
| `herstelschikking.datumBeslissing` | ja | string (date) |
| `herstelschikking.datumBeslissingDefinitief` |  | string (date) |
| `herstelschikking.einddatum` |  | string (date) |
| `herstelschikking.stukId` | ja | string (uuid) |
| `herstelschikking.bestuursdwang` | ja | boolean |
| `herstelschikking.regresOfRetentie` |  | `RegresOfRetentieDto` |
| `herstelschikking.regresOfRetentie.type` | ja | codelijst `RegresOfRetentieEnum` |
| `herstelschikking.regresOfRetentie.percentage` | ja | number |
| `herstelschikking.kosten` |  | `KostenDto` |
| `herstelschikking.kosten.bedrag` | ja | `BedragDto` |
| `herstelschikking.dwangsom` | ja | `DwangsomDto` |
| `herstelschikking.dwangsom.aanwezig` | ja | boolean |
| `herstelschikking.dwangsom.omschrijving` |  | string |
| `herstelschikking.waarborg` |  | `WaarborgDto` |
| `herstelschikking.waarborg.bedrag` | ja | `BedragDto` |
| `herstelschikking.bedrag` |  | `BedragDto` |
| `herstelschikking.bedrag.waarde` | ja | number |
| `herstelschikking.bedrag.valuta` | ja | codelijst `ValutaEnum` |
| `herstelschikking.maatregelenAanwezig` | ja | boolean |
| `herstelschikking.soortMaatregelen` |  | lijst van codelijst `SoortMaatregelEnum` |
| `bestuurlijkeBeveiligingsbeslissing` |  | `PostPubliekeSchadeBeslissingBestuurlijkeBeveiligingsbeslissingDto` |
| `bestuurlijkeBeveiligingsbeslissing.publiekeSchadeIds` | ja | lijst van string (uuid) |
| `bestuurlijkeBeveiligingsbeslissing.adressantIds` |  | lijst van string (uuid) |
| `bestuurlijkeBeveiligingsbeslissing.datumBeslissing` | ja | string (date) |
| `bestuurlijkeBeveiligingsbeslissing.datumBeslissingDefinitief` |  | string (date) |
| `bestuurlijkeBeveiligingsbeslissing.einddatum` |  | string (date) |
| `bestuurlijkeBeveiligingsbeslissing.bestuursdwang` | ja | boolean |
| `bestuurlijkeBeveiligingsbeslissing.dwangsom` | ja | `DwangsomDto` |
| `bestuurlijkeBeveiligingsbeslissing.dwangsom.aanwezig` | ja | boolean |
| `bestuurlijkeBeveiligingsbeslissing.dwangsom.omschrijving` |  | string |
| `bestuurlijkeBeveiligingsbeslissing.stukId` | ja | string (uuid) |
| `bestuurlijkeBeveiligingsbeslissing.verzegeling` | ja | `VerzegelingDto` |
| `bestuurlijkeBeveiligingsbeslissing.verzegeling.verzegeld` | ja | boolean |
| `bestuurlijkeBeveiligingsbeslissing.verzegeling.omschrijving` |  | string |
| `bestuurlijkeBeveiligingsbeslissing.mondelingeBeslissing` | ja | boolean |
| `gerechtelijkeBeveiligingsbeslissing` |  | `PostPubliekeSchadeBeslissingGerechtelijkeBeveiligingsbeslissingDto` |
| `gerechtelijkeBeveiligingsbeslissing.publiekeSchadeIds` | ja | lijst van string (uuid) |
| `gerechtelijkeBeveiligingsbeslissing.adressantIds` |  | lijst van string (uuid) |
| `gerechtelijkeBeveiligingsbeslissing.datumBeslissing` | ja | string (date) |
| `gerechtelijkeBeveiligingsbeslissing.datumBeslissingDefinitief` |  | string (date) |
| `gerechtelijkeBeveiligingsbeslissing.einddatum` |  | string (date) |
| `gerechtelijkeBeveiligingsbeslissing.bestuursdwang` | ja | boolean |
| `gerechtelijkeBeveiligingsbeslissing.dwangsom` | ja | `DwangsomDto` |
| `gerechtelijkeBeveiligingsbeslissing.dwangsom.aanwezig` | ja | boolean |
| `gerechtelijkeBeveiligingsbeslissing.dwangsom.omschrijving` |  | string |
| `gerechtelijkeBeveiligingsbeslissing.stukId` | ja | string (uuid) |
| `gerechtelijkeBeveiligingsbeslissing.verzegeling` | ja | `VerzegelingDto` |
| `gerechtelijkeBeveiligingsbeslissing.verzegeling.verzegeld` | ja | boolean |
| `gerechtelijkeBeveiligingsbeslissing.verzegeling.omschrijving` |  | string |
| `gerechtelijkeBeveiligingsbeslissing.rechtbank` | ja | `RechtbankDto` |
| `gerechtelijkeBeveiligingsbeslissing.rechtbank.type` | ja | codelijst `RechtbankTypeEnum` |
| `gerechtelijkeBeveiligingsbeslissing.rechtbank.omschrijving` |  | string |
| `publiekeHerstelvordering` |  | `PostPubliekeSchadeBeslissingPubliekeHerstelvorderingDto` |
| `publiekeHerstelvordering.publiekeSchadeIds` | ja | lijst van string (uuid) |
| `publiekeHerstelvordering.adressantIds` | ja | lijst van string (uuid) |
| `publiekeHerstelvordering.datumBeslissing` | ja | string (date) |
| `publiekeHerstelvordering.einddatum` |  | string (date) |
| `publiekeHerstelvordering.stukId` | ja | string (uuid) |
| `publiekeHerstelvordering.kosten` |  | `KostenDto` |
| `publiekeHerstelvordering.kosten.bedrag` | ja | `BedragDto` |
| `publiekeHerstelvordering.dwangsom` | ja | `DwangsomDto` |
| `publiekeHerstelvordering.dwangsom.aanwezig` | ja | boolean |
| `publiekeHerstelvordering.dwangsom.omschrijving` |  | string |
| `publiekeHerstelvordering.bedrag` |  | `BedragDto` |
| `publiekeHerstelvordering.bedrag.waarde` | ja | number |
| `publiekeHerstelvordering.bedrag.valuta` | ja | codelijst `ValutaEnum` |
| `publiekeHerstelvordering.soortMaatregelen` |  | lijst van codelijst `SoortMaatregelEnum` |
| `gerechtelijkeHerstelbeslissing` |  | `PostPubliekeSchadeBeslissingGerechtelijkeHerstelbeslissingDtoV2` |
| `gerechtelijkeHerstelbeslissing.publiekeSchadeIds` | ja | lijst van string (uuid) |
| `gerechtelijkeHerstelbeslissing.adressantIds` | ja | lijst van string (uuid) |
| `gerechtelijkeHerstelbeslissing.datumBeslissing` | ja | string (date) |
| `gerechtelijkeHerstelbeslissing.datumBeslissingDefinitief` |  | string (date) |
| `gerechtelijkeHerstelbeslissing.dwangsom` | ja | `DwangsomDto` |
| `gerechtelijkeHerstelbeslissing.dwangsom.aanwezig` | ja | boolean |
| `gerechtelijkeHerstelbeslissing.dwangsom.omschrijving` |  | string |
| `gerechtelijkeHerstelbeslissing.kosten` |  | `KostenDto` |
| `gerechtelijkeHerstelbeslissing.kosten.bedrag` | ja | `BedragDto` |
| `gerechtelijkeHerstelbeslissing.stukId` | ja | string (uuid) |
| `gerechtelijkeHerstelbeslissing.rechtbank` | ja | `RechtbankDto` |
| `gerechtelijkeHerstelbeslissing.rechtbank.type` | ja | codelijst `RechtbankTypeEnum` |
| `gerechtelijkeHerstelbeslissing.rechtbank.omschrijving` |  | string |
| `gerechtelijkeHerstelbeslissing.einddatum` |  | string (date) |
| `gerechtelijkeHerstelbeslissing.bedrag` |  | `BedragDto` |
| `gerechtelijkeHerstelbeslissing.bedrag.waarde` | ja | number |
| `gerechtelijkeHerstelbeslissing.bedrag.valuta` | ja | codelijst `ValutaEnum` |
| `gerechtelijkeHerstelbeslissing.maatregelenAanwezig` | ja | boolean |
| `gerechtelijkeHerstelbeslissing.soortMaatregelen` |  | lijst van codelijst `SoortMaatregelEnum` |
| `dagvaarding` |  | `PostPubliekeSchadeBeslissingDagvaardingDto` |
| `dagvaarding.publiekeSchadeIds` | ja | lijst van string (uuid) |
| `dagvaarding.adressantIds` | ja | lijst van string (uuid) |
| `dagvaarding.datumBeslissing` | ja | string (date) |
| `dagvaarding.stukId` | ja | string (uuid) |
| `dagvaarding.herstelOfBeveiliging` | ja | codelijst `HerstelOfBeveiliging` |
| `dagvaarding.bedrag` |  | `BedragDto` |
| `dagvaarding.bedrag.waarde` | ja | number |
| `dagvaarding.bedrag.valuta` | ja | codelijst `ValutaEnum` |
| `dagvaarding.soortMaatregelen` |  | lijst van codelijst `SoortMaatregelEnum` |
| `akte85Paragraaf4` |  | `PostPubliekeSchadeBeslissingAkte85Paragraaf4Dto` |
| `akte85Paragraaf4.publiekeSchadeIds` | ja | lijst van string (uuid) |
| `akte85Paragraaf4.adressantIds` | ja | lijst van string (uuid) |
| `akte85Paragraaf4.datumBeslissing` | ja | string (date) |
| `akte85Paragraaf4.datumBeslissingDefinitief` |  | string (date) |
| `akte85Paragraaf4.stukId` | ja | string (uuid) |
| `beroepsbeslissing` |  | `PostPubliekeSchadeBeslissingBeroepsbeslissingDtoV2` |
| `beroepsbeslissing.publiekeSchadeIds` | ja | lijst van string (uuid) |
| `beroepsbeslissing.adressantIds` |  | lijst van string (uuid) |
| `beroepsbeslissing.stukId` | ja | string (uuid) |
| `beroepsbeslissing.datumBeslissing` | ja | string (date) |
| `beroepsbeslissing.datumBeslissingDefinitief` |  | string (date) |
| `beroepsbeslissing.beslissingsinstantie` | ja | codelijst `BeroepsbeslissingsinstantieEnum` |
| `beroepsbeslissing.herstelOfBeveiliging` | ja | codelijst `HerstelOfBeveiliging` |
| `beroepsbeslissing.bestuursdwang` | ja | boolean |
| `beroepsbeslissing.dwangsom` | ja | `DwangsomDto` |
| `beroepsbeslissing.dwangsom.aanwezig` | ja | boolean |
| `beroepsbeslissing.dwangsom.omschrijving` |  | string |
| `beroepsbeslissing.verzegeling` |  | `VerzegelingDto` |
| `beroepsbeslissing.verzegeling.verzegeld` | ja | boolean |
| `beroepsbeslissing.verzegeling.omschrijving` |  | string |
| `beroepsbeslissing.bevestigingOfAanpassing` | ja | codelijst `BevestigingOfAanpassingEnum` |
| `beroepsbeslissing.kosten` |  | `KostenDto` |
| `beroepsbeslissing.kosten.bedrag` | ja | `BedragDto` |
| `beroepsbeslissing.einddatum` |  | string (date) |
| `beroepsbeslissing.maatregelenAanwezig` |  | boolean |
| `beroepsbeslissing.soortMaatregelen` |  | lijst van codelijst `SoortMaatregelEnum` |
| `beroepsbeslissing.bedrag` |  | `BedragDto` |
| `beroepsbeslissing.bedrag.waarde` | ja | number |
| `beroepsbeslissing.bedrag.valuta` | ja | codelijst `ValutaEnum` |
| `beslissingOpHandhavingsverzoek` |  | `PostPubliekeSchadeBeslissingBeslissingOpHandhavingsverzoekDto` |
| `beslissingOpHandhavingsverzoek.publiekeSchadeIds` | ja | lijst van string (uuid) |
| `beslissingOpHandhavingsverzoek.adressantIds` | ja | lijst van string (uuid) |
| `beslissingOpHandhavingsverzoek.datumBeslissing` | ja | string (date) |
| `beslissingOpHandhavingsverzoek.datumBeslissingDefinitief` |  | string (date) |
| `beslissingOpHandhavingsverzoek.ontvankelijk` | ja | boolean |
| `beslissingOpHandhavingsverzoek.stukId` | ja | string (uuid) |

### PostVervolgstapDto

Gebruikt in `POST /aansluiter/v1/hersteldossiers/{hersteldossierId}/hersteldossier-beslissingen/{hersteldossierBeslissingId}/vervolgstappen`, `POST /aansluiter/v1/publieke-schade-beslissingen/{publiekeSchadeBeslissingId}/vervolgstappen`.

| Veld | Verplicht | Type |
|---|---|---|
| `soortVervolgstap` | ja | codelijst `SoortVervolgstapEnum` |
| `datum` | ja | string (date) |
| `einddatum` |  | string (date) |
| `stukId` |  | string (uuid) |

### PutUitvoerbaarTeWaarmerkenDto

Gebruikt in `PUT /aansluiter/v1/hersteldossiers/{hersteldossierId}/hersteldossier-beslissingen/{hersteldossierBeslissingId}/uitvoerbaar-waarmerken`, `PUT /aansluiter/v1/publieke-schade-beslissingen/{publiekeSchadeBeslissingId}/uitvoerbaar-waarmerken`, `PUT /aansluiter/v1/sanctiedossiers/{sanctiedossierId}/sanctiebeslissingen/{sanctiebeslissingId}/uitvoerbaar-waarmerken`.

| Veld | Verplicht | Type |
|---|---|---|
| `stukId` |  | string (uuid) |
| `datumUitvoerbaarGewaarmerkt` |  | string (date) |

### PostHersteldossierDtoV2

Gebruikt in `POST /aansluiter/v2/hersteldossiers`.

| Veld | Verplicht | Type |
|---|---|---|
| `herstelprocedureId` | ja | string (uuid) |
| `adressantId` | ja | string (uuid) |
| `stukIds` | ja | lijst van string (uuid) |

### PostHersteldossierBeslissingDto

Gebruikt in `POST /aansluiter/v1/hersteldossiers/{hersteldossierId}/hersteldossier-beslissingen`, `POST /aansluiter/v2/hersteldossiers/{hersteldossierId}/hersteldossier-beslissingen`.

| Veld | Verplicht | Type |
|---|---|---|
| `type` | ja | codelijst `HersteldossierBeslissingTypeEnum` |
| `beslissingsinstantie` | ja | codelijst `HersteldossierBeslissingsinstantieEnum` |
| `datumBeslissing` | ja | string (date) |
| `datumBeslissingDefinitief` |  | string (date) |
| `bestuursdwang` |  | boolean |
| `bevestigingOfAanpassing` |  | codelijst `BevestigingOfAanpassingEnum` |
| `kosten` |  | `KostenDto` |
| `kosten.bedrag` | ja | `BedragDto` |
| `kosten.bedrag.waarde` | ja | number |
| `kosten.bedrag.valuta` | ja | codelijst `ValutaEnum` |
| `dwangsom` | ja | `DwangsomDto` |
| `dwangsom.aanwezig` | ja | boolean |
| `dwangsom.omschrijving` |  | string |
| `waarborg` |  | `WaarborgDto` |
| `waarborg.bedrag` | ja | `BedragDto` |
| `waarborg.bedrag.waarde` | ja | number |
| `waarborg.bedrag.valuta` | ja | codelijst `ValutaEnum` |
| `stukId` | ja | string (uuid) |
| `einddatum` |  | string (date) |
| `bedrag` |  | `BedragDto` |
| `bedrag.waarde` | ja | number |
| `bedrag.valuta` | ja | codelijst `ValutaEnum` |
| `soortMaatregelen` |  | lijst van codelijst `SoortMaatregelEnum` |

### PostHersteldossierStukDto

Gebruikt in `POST /aansluiter/v1/hersteldossiers/{hersteldossierId}/stukken`.

| Veld | Verplicht | Type |
|---|---|---|
| `stukId` | ja | string (uuid) |
