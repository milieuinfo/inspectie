# Platform: wat vastligt

**Stand:** eerste versie (17/12/2026), afgeleid uit de repo's van het team (bbp, armos-registraties,
armos-observaties, armos-data-ingest, armos-spark-aggregate, versa-config, de armos-config-repo's,
jenkins-library, cumuli-k8s-config, spring-boot-trein). Wat *te bevestigen* is, vraagt de tech lead
na bij het platformteam vóór workshop 1.

Dit ligt vast en komt niet op de agenda van de workshops (beslist 17/12/2026). Wat het team wél kan
heropenen, het vertrekpunt uit bbp en ARMOS, staat in de
[pre-read van workshop 1](workshops/01-drivers-en-vertrekpunt/voorbereiding.md#deel-c--het-vertrekpunt-uit-bbp-en-armos).

Geen secrets, Vault-waarden of credentials in dit bestand.

## Runtime en deployment

| Onderdeel | Wat | Bron |
|---|---|---|
| Kubernetes | omgevingen `on` (ontwikkel), `oe` (oefen), `pr` (productie), plus `build` voor CI; per omgeving een eigen ArgoCD | armos-observaties-config, `docs/rendered-manifest-pattern.md` |
| GitOps | een config-repo per app (KCL) in het *rendered manifest pattern*: Jenkins rendert per omgeving naar `generated/`, ArgoCD rolt dat uit; wijzigingen via een MR; ArgoCD-project `codebusters` | armos-observaties-config |
| Golden path | de KCL-module `cumuli-k8s-config` (Server, CronJob, Job) | cumuli-k8s-config, `docs/aan-de-slag.md` |
| Veilige defaults | niet-root, read-only root-filesystem (schrijven enkel in `/tmp` of volumes), seccomp, resource-requests en -limits, probes `/healthz` en `/readyz` | cumuli-k8s-config |
| Netwerk | **default deny**; elke uitgaande host en poort expliciet opengezet (Cilium); ingress via Traefik met Gateway API, `internal` of `public` | cumuli-k8s-config |
| Secrets | alleen in Vault, via External Secrets; placeholders in `application.yml` | cumuli-k8s-config, `docs/secrets.md` in de config-repo's |
| Logging | ECS-structured logging; audit-events met `logtype: AUDIT_LOG` naar een **aparte auditlog-output** | cumuli-k8s-config (`SpringEcsWithAuditLogging`) |
| Beheer | Spring Boot Admin; actuator, probes en Jolokia op een aparte poort | cumuli-k8s-config |
| Migraties | Flyway als aparte Job (ArgoCD sync-hook) vóór de uitrol; de app migreert niet zelf in productie | config-repo's |
| Quota | per namespace krap: in de huidige apps maximaal **twee replicas** en een beperkte geheugenlimiet | versa-config, `modules/server.k` |
| Volumes | Ceph (CephFS of RBD), ephemeral volumes, emptyDir | cumuli-k8s-config, `docs/volumes.md` |

## Gedeelde diensten

| Dienst | Hoe | Opmerking |
|---|---|---|
| PostgreSQL | **een databank per app op een VM**, gescheiden gebruikers voor DDL en DML; geen operator in de cluster | versie *te bevestigen* (lokaal 16, bbp 18) |
| S3-opslag | MinIO, bereikbaar via een loadbalancer | bbp gebruikt het voor stukken |
| Elasticsearch | op een VM | bbp gebruikt het voor zoeken |
| Keycloak | realm `omgeving` (OIDC), met ACM/IDM als provider `vlaanderen`; systeemgebruiker via client credentials; een Keycloak-client per app via de KCL-module `keycloak-client` | |
| Message broker | **geen**: achtergrondwerk loopt via ShedLock, db-scheduler of een outbox in de eigen databank | |

## Dataplatform

| Onderdeel | Wat |
|---|---|
| Opslag | Iceberg-tabellen op S3 (MinIO), Apache Polaris als catalog |
| Verwerking | Spark (jobs op het platformimage `spark-base`), orkestratie met Argo Workflows |
| Bevragen | Trino |
| Aanleveren | parquet in een zip, via de data-ingest-API, met de **data-ingest-library** (wordt veralgemeend voor heel Omgeving); contract als YAML in een aparte repo; laden **op kolompositie** |
| Terugstromen | LDES-streams van het platform, door de app met LDIO in een eigen schema geschreven; apps bevragen het datalake niet rechtstreeks |

Wat dit voor DBS betekent: [onderzoeksnota](onderzoek/datalake-codelijsten-bronnen.md).

## Bouwen en uitbrengen

| Onderdeel | Wat |
|---|---|
| Jenkins-library | Cumulus: build (Maven met JDK 25, BuildKit), Docker-in-Docker voor Testcontainers, Cypress, KCL |
| Kwaliteit | Trivy (faalt op HIGH en CRITICAL), Sonar met JaCoCo en Surefire |
| Images | twee per app: de applicatie en `-migrate` (Flyway); base image Liberica OpenJRE 25 (Alpine); alles via de Artifactory-mirror (Docker Hub is niet bereikbaar) |
| Releases | snapshot automatisch naar `on`, release naar `oe`, promotie naar `pr` in de config-job; imagetags met digest voor `oe` en `pr`; releases enkel van `main` of een releasebranch |

## Gedeelde bibliotheken

| Bibliotheek | Wat | Voor DBS |
|---|---|---|
| spring-boot-trein | release train van de cumuli-componenten: parent `cumuli-spring-boot-parent` en BOM `cumuli-bom`, versie volgt Spring Boot (actief: 4.1); een app werkt alleen parent en BOM bij | vertrekpunt; Java 21-bytecode, gebouwd met JDK 25 |
| componenten in de trein | `cumuli-cqs-*` (core, acl, graphql, rsql), `coo-*` (OAuth2/OIDC, user-store), storage-starter (S3), digitaalondertekenen, basisregisters, core-gis, downloadservice, data-common (parquet, document), actuator-starter, proxy's | kandidaten: digitaalondertekenen (V12), basisregisters (V15), storage (V13) |
| data-ingest-library | aanlevering aan het dataplatform | **vast**: wordt veralgemeend |
| codelijst-library | codelijsten uit de `codelijst-*`-pijplijn inlezen | **vast**: wordt veralgemeend |

## Een nieuwe app heeft minimaal nodig

- twee images (app en migrate) in de registry;
- een config-repo naar het model van armos-observaties-config;
- een Vault-store voor de app;
- een Keycloak-client;
- een databank-VM met een DDL- en een DML-gebruiker;
- interne en externe hostnamen, en de lijst van uitgaande verbindingen;
- een ArgoCD-applicatie in het project `codebusters`.

## Te bevestigen door het platformteam

| Vraag | Waarom het telt |
|---|---|
| Monitoring en alerting (Prometheus, Grafana, …) | beschikbaarheid van de VHP-doorgifte en de termijnbewaking (UC22, UC24) |
| Waar de logs en de auditlog terechtkomen, en hoe lang | logging van raadplegingen (V10) en bewaartermijnen (V24, beslisdocument A17) |
| Backups en herstel van de databank en van S3 | ondertekende stukken zijn bewijsstukken |
| Postgres-versie (en PostGIS) | locaties van controles en vaststellingen |
| Wat het dataplatform aanbiedt om cijfers aan gebruikers te tonen (BI, dashboards) | kerncijfers (UC71) |
| Of een veralgemeende data-ingest- en codelijst-library al gepland is, en wanneer | release 2 (V20) en release 0 (V09) |
