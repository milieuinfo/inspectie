---
begin: []
eind: [T20, T25, T27]
start: true
---

# UC27 — VHP-notificatie verwerken

| | |
|---|---|
| Context | systeem |
| Primaire actor | DBS (de applicatie) |
| Andere actoren | VHP (notificatie-module), toezichthouder, HHM |
| Trigger | het VHP meldt een gebeurtenis over een dossier of stuk van ons |

Overzicht van de keten: [`analyse/use-cases.md`](../../../../analyse/use-cases.md).

## Doel

Wat in het VHP gebeurt door anderen (parket, beboetingsinstantie, de kennisgevingsdienst) bij onze
dossiers inlezen, zodat de toezichthouder weet wanneer hij moet handelen en wanneer een feit afgehandeld
is.

## Begintoestand

Een notificatie van het VHP over een handhavingsdossier, vastgesteld feit, stuk of kennisgeving van ons.

## Hoofdscenario

1. Het systeem haalt de notificatie op en zoekt het betrokken dossier op de VHP-id.
2. Volgens het soort notificatie:
   - **handhavingsbeslissing** (sepot, opsporingsonderzoek, bestuurlijke vervolging, …) of stuk
     toegevoegd aan een beslissing: het systeem bewaart de VHP-id en de soort, en sluit het spoor
     **sanctie** van het feit bij een definitieve beslissing. Een sepot sluit niets: het bestuurlijk
     sepot is voorlopig en herroepbaar (Kaderdecreet, art. 2, 8°). Het feit is afgehandeld als ook het
     spoor herstel gesloten is (UC28);
   - **kennisgeving gefaald**: status per ontvanger bijwerken (UC23) en een taak maken;
   - **stuk toegevoegd aan een vastgesteld feit** van het type *beslissingsfiche parket*
     (`STUK_TOEGEVOEGD_AAN_VASTGESTELD_FEIT`; beslisdocument, A13): het systeem toont de beslissing van
     het parket bij het feit en het handhavingsdossier. Heeft het feit precies één manueel
     geregistreerde beslissing van het parket zonder koppeling (UC30), dan vervangt het VHP-stuk het
     eigen stuk, met behoud van het commentaar, en volgt hooguit een melding. Bij twijfel (meerdere
     zonder koppeling, of de fiche bij een ander feit van het dossier) kiest de gebruiker. Anders maakt
     het systeem een taak **beslissing van het parket beoordelen** voor de behandelaar van het dossier:
     de beslissing lezen, beoordelen of het spoor **sanctie** gesloten is (het systeem stelt het
     afsluiten voor, A3; het sluit niets vanzelf) en of er voor ons een stap volgt. Is het dossier al
     gesloten, dan blijft het gesloten; volgt er nog een stap, dan heropent de HHM het (UC28);
   - **stuk toegevoegd** door een andere instantie: verwijzing bewaren en de toezichthouder melden;
     gaat het om een beslissing of beroep bij een van onze maatregelen- of hersteldossiers, dan hoeft
     UC30 die niet meer te registreren;
   - **overdracht toegevoegd** aan onze herstelinstantie: een taak *overdracht evalueren* met de einddatum
     van de bekrachtiging (T27, UC29); **overdracht geannuleerd**: die taak vervalt;
   - **overdracht geaccepteerd** of **geweigerd** bij een overdracht van ons (UC29, variant): bij
     aanvaarding is het spoor herstel van de feiten in dat maatregelendossier gesloten (beslisdocument,
     A3); bij weigering een taak om een andere herstelinstantie aan te spreken;
   - **stuk toegevoegd aan een herstel- of beveiligingsbeslissing** van het type
     *bekrachtigingsbeslissing*: de bekrachtiging van onze beveiligingsbeslissing bewaren; de termijn van
     veertien dagen stopt (UC24).
3. Het systeem maakt een taak of melding in de werkvoorraad als er actie nodig is.

## Alternatieve en uitzonderingsscenario's

- **Beslissingen van het parket** worden nu nog niet in het VHP geregistreerd: dan komt er geen
  notificatie. Komt de beslissing per mail of post, dan registreert de toezichthouder ze in UC30;
  anders sluit de behandelaar het dossier manueel af (UC28).

## Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| **T25 feit afgehandeld** | UC28 handhavingsdossier afsluiten |
| **T20 kennisgeving mislukt** | UC23 |
| **T27 overdracht ontvangen** | UC29 |
| taak in de werkvoorraad | UC94 |

## Gegevens

Notificatie (soort, tijdstip), VHP-id van de handhavingsbeslissing (VHP-domein: alleen de identificator
bewaren), beslissing van het parket (VHP-id van de beslissingsfiche, koppeling met een manuele
registratie), status van de feiten.

## Regelgeving

Kaderdecreet, art. 4: de entiteit van de auteur van een pv of verslag van vaststelling kan steeds in
kennis gesteld worden van navolgende beslissingen van beboetings- of herstelinstanties. Art. 38: info van
het openbaar ministerie bij seponering.

## VHP

Notificatie-module (`TypeNotificatieEnum`); de beslissing van het parket is een stuk van het type
`BESLISSINGSFICHE_PARKET` (`TypeBestuursdocumentEnumV3`). Handhavingsbeslissing en sanctiedossier zijn **VHP-domein**: alleen de identificator
bewaren en opzoeken, niet nabouwen (`vhp-afstemming.md`, zone 3).

## Bron

`vhp-afstemming.md` §1 (handhavingsbeslissing, kennisgeving).

## Open vragen

In het [beslisdocument](../../../../analyse/beslisdocument.md): C12 (wie een beslissingsfiche van het parket mag toevoegen).
