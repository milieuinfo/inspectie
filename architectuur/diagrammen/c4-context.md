# C4-niveau 1: systeemcontext van DBS

**Stand:** ontwerp voor workshop 2 (17/12/2026), afgeleid uit de use cases, de actoren
(`analyse/use-cases.md`) en de voorzieningen V01–V28 (`analyse/releaseplan.yml`). Nog niets hiervan is
beslist. Stippellijnen zijn koppelingen waarvan bron of kanaal open is
([onderzoeksnota](../onderzoek/datalake-codelijsten-bronnen.md)).

```mermaid
flowchart LR
    subgraph GEBRUIKERS["Gebruikers"]
        TH["Toezichthouder<br/>(TH1, TH2)<br/><i>kantoor en terrein</i>"]
        HHM["Handhavingsmanager<br/>(HHM, ondertekengroep)"]
        FB["Functioneel beheer<br/><i>sjablonen, formulieren,<br/>keuzelijsten</i>"]
    end

    DBS["<b>DBS</b><br/>inspectie-applicatie<br/><i>van aanleiding tot afsluiten<br/>van het handhavingsdossier</i>"]

    subgraph EXTERN["Externe systemen"]
        VHP["VHP<br/>Vlaams Handhavingsplatform"]
        TOBE["TOBE<br/>monstername en analyse"]
        DO["Digitaal Ondertekenen<br/>(Digitaal Vlaanderen)"]
        IAM["Keycloak omgeving<br/>+ ACM/IDM"]
        REG["Basisregisters<br/>KBO, adressen, percelen"]
        DP["Dataplatform<br/>(datalake)"]
        CL["Codelijsten<br/>codelijst-* en VHP"]
        EXPL["Bron exploitaties,<br/>inrichtingen, installaties<br/><i>open: A4</i>"]
        RISK["Risicoklassen<br/>GPBV, Seveso"]
        MAIL["E-mail<br/><i>nice to have</i>"]
    end

    TH -->|"controles, vaststellingen,<br/>bestuursdocumenten"| DBS
    HHM -->|"nalezen, ondertekenen,<br/>opvolgen, kerncijfers"| DBS
    FB -->|"beheer"| DBS

    DBS -->|"dossiers, feiten, stukken,<br/>beslissingen, kennisgevingen (V06)"| VHP
    VHP -->|"inlezing dossiers (V07),<br/>notificaties (UC27)"| DBS
    DBS <-->|"analyseopdracht, resultaten<br/>(V19, vanaf release 5)"| TOBE
    DBS <-->|"gekwalificeerde handtekening (V12)"| DO
    DBS -->|"aanmelden, rollen (V04, V05)"| IAM
    DBS -->|"opzoeken (V15)"| REG
    DBS -->|"aanlevering kerncijfers (V20)"| DP
    CL -->|"codelijsten (V09)"| DBS
    EXPL -.->|"stamdossier"| DBS
    RISK -.->|"V28 (later)"| DBS
    DBS -.->|"meldingen (V22)"| MAIL

    style GEBRUIKERS fill:#f2f2f2,stroke:#888,color:#000
    style EXTERN fill:#f2f2f2,stroke:#888,color:#000
    style TH fill:#08427b,stroke:#052e56,color:#fff
    style HHM fill:#08427b,stroke:#052e56,color:#fff
    style FB fill:#08427b,stroke:#052e56,color:#fff
    style DBS fill:#1168bd,stroke:#0b4884,color:#fff
    style VHP fill:#999999,stroke:#6b6b6b,color:#fff
    style TOBE fill:#999999,stroke:#6b6b6b,color:#fff
    style DO fill:#999999,stroke:#6b6b6b,color:#fff
    style IAM fill:#999999,stroke:#6b6b6b,color:#fff
    style REG fill:#999999,stroke:#6b6b6b,color:#fff
    style DP fill:#999999,stroke:#6b6b6b,color:#fff
    style CL fill:#999999,stroke:#6b6b6b,color:#fff
    style EXPL fill:#cccccc,stroke:#6b6b6b,color:#000
    style RISK fill:#cccccc,stroke:#6b6b6b,color:#000
    style MAIL fill:#cccccc,stroke:#6b6b6b,color:#000
```

Kleuren volgen de C4-conventie: donkerblauw voor personen, blauw voor het systeem zelf, grijs voor
externe systemen; lichtgrijs met stippellijn voor wat nog open is.

## Koppelingen

| Systeem | Richting | Use cases | Voorziening | Release | Uit bbp of cumuli te hergebruiken |
|---|---|---|---|---|---|
| VHP | beide | UC22, UC23, UC27, UC31 (en via UC22 de hele documentketen) | V06, V07, V09 | R0–R1 | VHP-client (OpenAPI) in bbp |
| Digitaal Ondertekenen | beide | UC21 | V12 | R1 | client in bbp, component `digitaalondertekenen` in de trein |
| Keycloak + ACM/IDM | uit | alle | V04, V05 | R0 | standaard (`coo-*`) |
| Basisregisters | uit | UC01, UC05, UC09 | V15 | R1 | component `basisregisters`; VKBO-client in armos-registraties |
| TOBE | beide | UC04, UC08, UC11 | V19 | R5 (tot dan alleen een verwijzing) | — |
| Dataplatform | uit | UC71 | V20 | R2 | data-ingest-library (wordt veralgemeend) |
| Codelijsten | in | UC09, UC83 | V09 | R0 | codelijst-library (wordt veralgemeend) |
| Exploitaties, inrichtingen, installaties | in | UC01–UC05, UC84 | — | R3? | open (A4) |
| Risicoklassen | in | UC84 | V28 | later | — |
| E-mail | uit | UC92–UC94 | V22 | nice to have | — |

## Voor workshop 2

Per koppeling komt een fiche in de pre-read: sync of async, foutpad, eigenaar, en wat al bestaat.
Kandidaat-sequentiediagrammen: *ondertekenen → opladen in het VHP → weigering → taak* (UC21, UC22,
T18) en *ondertekenen bij uitval van Digitaal Ondertekenen → noodprocedure* (UC21).
