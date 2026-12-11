---
begin: [T04, T05]
eind: [T07]
---

# UC08 — Monstername uitvoeren

| | |
|---|---|
| Context | **terrein** |
| Primaire actor | toezichthouder (TH1) |
| Andere actoren | belanghebbende (aanwezig), TH2 of getuige, TOBE |
| Trigger | een inspectietype van de gestarte controle vraagt een monster |

Overzicht van de keten: [`analyse/use-cases.md`](../../../../analyse/use-cases.md).

## Doel

Een monster nemen, het monsternameverslag laten ondertekenen en de analyseopdracht naar het labo
(TOBE) sturen.

## Begintoestand

**T05 controle gestart**, met of zonder **T04 monstername voorbereid**.

## Hoofdscenario

1. De toezichthouder selecteert het **monsternamenummer** (voorbereid) of opent de monstername in TOBE
   op basis van het emissiepunt.
2. Het systeem haalt de gegevens uit de controle op (toezichthouders, dag); de toezichthouder vult aan:
   herkomst van het monster, wijze van monstername, plaats van monstername (omschrijving).
3. Hij registreert de **meetgegevens ter plaatse** (in TOBE).
4. Hij neemt een **foto van de monsternamelocatie**.
5. Het systeem registreert de **tijdstempel**.
6. Is de belanghebbende aanwezig, dan selecteert de toezichthouder de belanghebbende en tekenen
   toezichthouder(s) en belanghebbende het **monsternameverslag**.
7. Het systeem verstuurt het **monsternameverslag en de analyseopdracht** naar TOBE.

## Alternatieve en uitzonderingsscenario's

- **Zonder koppeling met TOBE** (tot de koppeling er is, releaseplan V19): de toezichthouder neemt het
  monster en maakt het verslag en de analyseopdracht in TOBE zoals nu, en registreert in DBS bij de
  controle alleen het **monsternamenummer** uit TOBE. Zo blijft zichtbaar welke analyse bij welke
  controle hoort. Het systeem maakt de opvolgtaak "analyseverslag" (UC24).
- **1a. Niet voorbereid (ad hoc)**: de toezichthouder maakt het emissiepunt en de analyseopdracht ter
  plaatse, zoals in UC04 stappen 1–6.
- **6a. Belanghebbende niet aanwezig**: het verslag wordt getekend door de toezichthouder(s) (en een
  tweede getuige); het systeem maakt een taak om de belanghebbende te informeren (wijze van informeren
  staat in het verslag).
- **6b. Tegenanalyse**: een monster bestaat uit twee identieke delen, één voor de analyse en één voor
  een eventuele tegenanalyse (behalve bij luchtverontreiniging). Het tweede deel wordt ter plaatse,
  tegen ontvangstbewijs, overhandigd aan wie het resultaat tegengeworpen kan worden, de exploitant of
  een vertegenwoordiger; het verslag vermeldt dat (Omgevingshandhavingsbesluit, bijlage 2, art. 12 en
  16).

## Eindtoestanden

| Eindtoestand | Volgende use case |
|---|---|
| **T07 monster genomen** (analyse loopt) | UC07 inspectietype afhandelen (verder), UC10 terreinwerk beëindigen |

## Gegevens

Monstername (tijdstip, plaats, wijze, herkomst, foto), monsternamenummer, ondertekend
monsternameverslag (stuk), analyseopdracht (verwijzing naar TOBE). In SSN/SOSA: een `sosa:Sampling`
met het monster als resultaat (later datavoorbeeld).

## Regelgeving

- Kaderdecreet, art. 15, §1, 2°: monsters nemen of laten nemen.
- Omgevingshandhavingsbesluit, bijlage 2 (modaliteiten voor de technische controles), o.a. art. 12
  (monster in twee delen) en art. 16 (deel voor de tegenanalyse, tegen ontvangstbewijs).

## VHP

Niet rechtstreeks; het monsternameverslag kan als bijlage met een pv mee (UC16).

## Bron

Userflow *controle registreren*: "open monstername in TOBE → Registreer meetgegevens → neem foto
monsternamelocatie → registreer timestamp → belanghebbende aanwezig? → selecteer belanghebbende →
Teken monsternameverslag → verzend monsternameverslag en analyse-opdracht".

## Open vragen

In het [beslisdocument](../../../../analyse/beslisdocument.md): B4.
